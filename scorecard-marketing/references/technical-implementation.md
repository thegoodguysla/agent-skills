# Scorecard Technical Implementation

Platform comparison, conditional logic patterns, PDF generation, and integration architecture.


## Table of Contents
1. [Platform Comparison](#platform-comparison)
2. [Scoring Logic Patterns](#scoring-logic-patterns)
3. [Conditional Logic Patterns](#conditional-logic-patterns)
4. [PDF Report Generation](#pdf-report-generation)
5. [Integration Architecture](#integration-architecture)
6. [Performance Optimization](#performance-optimization)
7. [Security Considerations](#security-considerations)

---

## Platform Comparison

### Dedicated Quiz/Scorecard Platforms

| Platform | Best For | Key Features | Limitations |
|----------|----------|--------------|-------------|
| **ScoreApp** | Full scorecard methodology | Built for scorecards, PDF reports, CRM integration | Pricing, learning curve |
| **Typeform** | Beautiful UX, simple quizzes | Great design, logic jumps, integrations | Limited scoring, no native PDF |
| **Outgrow** | Interactive calculators | Calculators, quizzes, polls, good analytics | Can feel template-y |
| **Interact** | Quiz funnels, e-commerce | Personality quizzes, product recommendations | Less suited for B2B scorecards |
| **Bucket.io** | Advanced branching | Complex logic, multiple outcomes | Steeper learning curve |

### Form Builders with Quiz Capabilities

| Platform | Best For | Key Features | Limitations |
|----------|----------|--------------|-------------|
| **Tally** | Simple, free option | Clean UI, logic, calculations | Limited design control |
| **JotForm** | Established forms | Calculations, PDF reports, payments | UI feels dated |
| **Gravity Forms** | WordPress sites | Deep WP integration, add-ons | WordPress only |
| **Cognito Forms** | Calculations + forms | Good calculation engine | Less marketing-focused |

### Custom Development

**When to build custom:**
- Unique scoring logic not supported by platforms
- Deep product integration required
- High volume with cost concerns
- Specific compliance requirements

**Tech stack options:**
- React/Next.js + headless CMS
- Static form with serverless functions
- WordPress + custom plugin
- Low-code (Webflow + integrations)

---

## Scoring Logic Patterns

### Simple Additive Scoring

Each answer adds points to a total.

```javascript
const questions = [
  {
    id: 'q1',
    options: [
      { value: 'never', points: 1 },
      { value: 'sometimes', points: 3 },
      { value: 'always', points: 5 },
    ]
  }
];

// answers maps question id -> submitted option value; points come from the option
function pointsFor(q, answers) {
  const option = (q.options || []).find(o => o.value === answers[q.id]);
  return option ? option.points : 0;
}

function calculateScore(answers, questions) {
  return questions
    .filter(q => shouldShowQuestion(q, answers))  // hidden questions have no answer
    .reduce((total, q) => total + pointsFor(q, answers), 0);
}
```

### Category-Based Scoring

Score multiple dimensions separately.

```javascript
const questions = [
  {
    id: 'q1',
    category: 'marketing',
    options: [
      { value: 'a', points: 1 },
      { value: 'b', points: 3 },
      { value: 'c', points: 5 },
    ]
  },
  {
    id: 'q2',
    category: 'operations',
    options: [...]
  }
];

function calculateCategoryScores(answers, questions) {
  const categories = {};

  questions.filter(q => q.category && shouldShowQuestion(q, answers)).forEach(q => {
    if (!categories[q.category]) {
      categories[q.category] = { total: 0, max: 0 };
    }

    const maxPoints = Math.max(0, ...(q.options || []).map(o => o.points));

    categories[q.category].total += pointsFor(q, answers);
    categories[q.category].max += maxPoints;
  });

  // Convert to percentages
  Object.keys(categories).forEach(cat => {
    const { total, max } = categories[cat];
    categories[cat].percentage = max > 0 ? Math.round((total / max) * 100) : 0;  // no NaN for unscored categories
  });

  return categories;
}
```

### Weighted Scoring

Some questions matter more than others.

```javascript
const questions = [
  {
    id: 'q1',
    weight: 2,  // Double importance
    options: [...]
  },
  {
    id: 'q2',
    weight: 1,  // Normal importance
    options: [...]
  }
];

function calculateWeightedScore(answers, questions) {
  let weightedTotal = 0;
  let maxWeightedTotal = 0;

  questions.filter(q => shouldShowQuestion(q, answers)).forEach(q => {
    const maxPoints = Math.max(0, ...(q.options || []).map(o => o.points));

    weightedTotal += pointsFor(q, answers) * (q.weight ?? 1);
    maxWeightedTotal += maxPoints * (q.weight ?? 1);
  });

  return maxWeightedTotal > 0 ? Math.round((weightedTotal / maxWeightedTotal) * 100) : 0;
}
```

### Tier Assignment

Map scores to meaningful tiers.

```javascript
// Use the same cutoffs everywhere (tiers, result copy, emails) so a score never
// gets one tier's label and another tier's advice
const TIER_CUTOFFS = { high: 70, medium: 40 };

function getTier(score) {
  if (score >= TIER_CUTOFFS.high) return { name: 'Advanced', level: 3 };
  if (score >= TIER_CUTOFFS.medium) return { name: 'Intermediate', level: 2 };
  return { name: 'Beginner', level: 1 };
}

// Category-specific tiers
function getCategoryTier(category, categoryScore) {
  // Each band runs from min (inclusive) up to the next band's min, so no score falls in a gap
  const tiers = {
    marketing: [
      { min: 0, name: 'Foundation' },
      { min: 40, name: 'Growing' },
      { min: 70, name: 'Optimized' },
    ],
    // Different tiers per category if needed
  };

  const bands = tiers[category] || tiers.marketing;
  return [...bands].reverse().find(t => categoryScore >= t.min);
}
```

---

## Conditional Logic Patterns

### Question Branching

Show different questions based on previous answers.

```javascript
const questions = [
  {
    id: 'business_type',
    text: 'What type of business are you?',
    // Same {value, points} shape as every other question, so scoring and validation work
    options: [
      { value: 'B2B', points: 0 },
      { value: 'B2C', points: 0 },
      { value: 'Both', points: 0 },
    ]
  },
  {
    id: 'b2b_sales',
    text: 'How long is your typical sales cycle?',
    showIf: { business_type: ['B2B', 'Both'] },
    options: [
      { value: 'under_30_days', points: 5 },
      { value: '30_90_days', points: 3 },
      { value: 'over_90_days', points: 1 },
    ]
  },
  {
    id: 'b2c_volume',
    text: 'How many customers do you serve monthly?',
    showIf: { business_type: ['B2C', 'Both'] },
    options: [
      { value: 'under_100', points: 1 },
      { value: '100_1000', points: 3 },
      { value: 'over_1000', points: 5 },
    ]
  }
];

function shouldShowQuestion(question, answers) {
  if (!question.showIf) return true;

  return Object.entries(question.showIf).every(([questionId, validValues]) => {
    const answer = answers[questionId];
    return validValues.includes(answer);
  });
}
```

### Dynamic Results

Show different content based on score patterns.

```javascript
const resultContent = {
  overall: {
    low: {
      headline: "You're just getting started",
      description: "Focus on fundamentals first...",
      cta: { text: "Get our beginner guide", url: "/guide" }
    },
    medium: {
      headline: "You have solid foundations",
      description: "Time to optimize and scale...",
      cta: { text: "Book a strategy call", url: "/call" }
    },
    high: {
      headline: "You're operating at high level",
      description: "Let's fine-tune for excellence...",
      cta: { text: "Explore advanced services", url: "/premium" }
    }
  },
  categories: {
    marketing: {
      low: "Your marketing needs attention. Start with...",
      medium: "Your marketing is working. Next step...",
      high: "Your marketing is strong. Consider..."
    }
  }
};

// One helper returns the content key ('low' | 'medium' | 'high') for a 0-100 score
// (TIER_CUTOFFS is defined under Tier Assignment above)
function contentLevel(percentage) {
  return percentage < TIER_CUTOFFS.medium ? 'low' : percentage < TIER_CUTOFFS.high ? 'medium' : 'high';
}

function getResultContent(scores) {
  return {
    overall: resultContent.overall[contentLevel(scores.overall)],
    categories: Object.entries(scores.categories)
      .map(([cat, score]) => ({
        category: cat,
        content: resultContent.categories[cat]?.[contentLevel(score.percentage)]
      }))
      .filter(entry => entry.content) // categories with no copy yet are left off the page
  };
}
```

---

## PDF Report Generation

### Server-Side Generation

**Popular options:**

| Tool | Language | Best For |
|------|----------|----------|
| Puppeteer | Node.js | HTML-to-PDF, complex layouts |
| PDFKit | Node.js | Programmatic PDF creation |
| WeasyPrint | Python | CSS-based PDF |
| wkhtmltopdf | CLI | Simple HTML-to-PDF |
| React-pdf | Node.js/React | React-based templates |

### Puppeteer Example

```javascript
const puppeteer = require('puppeteer');

async function generatePDF(data) {
  const browser = await puppeteer.launch();
  try {
    const page = await browser.newPage();

    // Load HTML template with data. renderTemplate must HTML-escape every
    // contact field (name, company, free-text answers): they come from the form.
    const html = renderTemplate('report.html', data);
    await page.setContent(html, { waitUntil: 'networkidle0' });

    // Generate PDF
    return await page.pdf({
      format: 'A4',
      printBackground: true,
      margin: { top: '1cm', right: '1cm', bottom: '1cm', left: '1cm' }
    });
  } finally {
    await browser.close();  // also on errors, so failed renders don't leak browsers
  }
}
```

### PDF Content Structure

```html
<!-- Page 1: Cover -->
<div class="page cover">
  <img src="logo.png" />
  <h1>Your Scorecard Results</h1>
  <p>Prepared for: {{ name }}</p>
  <p>Date: {{ date }}</p>
</div>

<!-- Page 2: Overall Score -->
<div class="page">
  <h2>Overall Score: {{ overallScore }}%</h2>
  <div class="score-gauge"><!-- Visual gauge --></div>
  <p>{{ overallInterpretation }}</p>
</div>

<!-- Page 3+: Category Details -->
{{ for category in categories }}
<div class="page">
  <h2>{{ category.name }}: {{ category.score }}%</h2>
  <p>{{ category.interpretation }}</p>
  <h3>Recommendations:</h3>
  <ul>
    {{ for rec in category.recommendations }}
    <li>{{ rec }}</li>
    {{ endfor }}
  </ul>
</div>
{{ endfor }}

<!-- Final Page: Next Steps -->
<div class="page">
  <h2>Your Next Steps</h2>
  <ol>
    {{ for step in nextSteps }}
    <li>{{ step }}</li>
    {{ endfor }}
  </ol>
  <div class="cta">
    <p>Ready to improve your score?</p>
    <p>Book a call: {{ ctaUrl }}</p>
  </div>
</div>
```

### Third-Party PDF Services

If building is too complex:
- **PDF.co** - API-based PDF generation
- **DocRaptor** - HTML-to-PDF API
- **Anvil** - PDF filling and generation

---

## Integration Architecture

### Data Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Landing   │────▶│   Quiz      │────▶│   Results   │
│    Page     │     │   Form      │     │    Page     │
└─────────────┘     └─────────────┘     └─────────────┘
                           │                    │
                           ▼                    ▼
                    ┌─────────────┐     ┌─────────────┐
                    │    Lead     │     │     PDF     │
                    │   Capture   │     │  Generation │
                    └─────────────┘     └─────────────┘
                           │                    │
              ┌────────────┴────────────┬───────┘
              ▼                         ▼
       ┌─────────────┐          ┌─────────────┐
       │     CRM     │          │    Email    │
       │  (HubSpot,  │          │   Service   │
       │ Salesforce) │          │  (Mailchimp)│
       └─────────────┘          └─────────────┘
```

### Webhook Integration

```javascript
// On quiz completion
async function handleQuizComplete(data) {
  const { answers, contact } = data;
  // Never trust scores sent by the browser: anyone can post a fake result.
  // scoreOnServer checks every answer against its question's allowed options
  // (rejecting the request on any unknown value), then builds the result from the 0-100 helpers:
  // { overall: calculateWeightedScore(...), tier: getTier(overall), categories: calculateCategoryScores(...) }.
  const scores = scoreOnServer(answers, QUESTIONS);

  // 1. Save the lead first, so a PDF failure never loses it
  await crmClient.createContact({
    email: contact.email,
    name: contact.name,
    properties: {
      scorecard_overall: scores.overall,
      scorecard_tier: scores.tier.name,
      ...formatCategoryScores(scores.categories)
    }
  });

  // 2. Generate PDF: map the data to exactly the fields the report template uses
  // CONTENT is your own copy table: text per tier and per category score band
  const reportData = {
    name: contact.name,
    date: new Date().toLocaleDateString('en-US', { dateStyle: 'long' }),
    overallScore: scores.overall,                                   // 0-100
    overallInterpretation: CONTENT.overall[scores.tier.name],
    // calculateCategoryScores returns { [category]: { total, max, percentage } }
    categories: Object.entries(scores.categories).map(([name, c]) => ({
      name,
      score: c.percentage,
      interpretation: CONTENT.categoryInterpretation(name, c.percentage),
      recommendations: CONTENT.categoryRecommendations(name, c.percentage),
    })),
    nextSteps: CONTENT.nextSteps[scores.tier.name],
    ctaUrl: BOOKING_URL,
  };
  const pdf = await generatePDF(reportData);
  // Store under a random key (never the email). The CRM keeps the key; links are signed
  // on demand, so an old CRM record never holds an expired URL
  const pdfKey = crypto.randomUUID();
  await uploadPDF(pdf, pdfKey);
  await crmClient.updateContact(contact.email, { scorecard_pdf_key: pdfKey });
  const pdfUrl = await signedUrlFor(pdfKey, { expiresIn: '7d' });  // for this email only

  // 3. Send email with results
  await emailClient.send({
    to: contact.email,
    template: 'scorecard-results',
    data: {
      name: contact.name,
      scores,
      pdfUrl
    }
  });

  // 4. Track analytics
  await analytics.track('scorecard_completed', {
    tier: scores.tier.name,
    overall_score: scores.overall
  });
}
```

### Zapier/Make Integration

For no-code connections:

**Trigger:** Webhook when quiz completes
**Actions:**
1. Add row to Google Sheet (backup)
2. Create/update HubSpot contact
3. Send email via Mailchimp
4. Post to Slack (for high scores)

---

## Performance Optimization

### Fast Loading

```javascript
// Lazy load questions
const [visibleQuestions, setVisibleQuestions] = useState(
  questions.slice(0, 3)
);

// Preload next questions
useEffect(() => {
  const nextIndex = visibleQuestions.length;
  if (nextIndex < questions.length) {
    // Preload next 2 questions
    const nextQuestions = questions.slice(nextIndex, nextIndex + 2);
    preloadImages(nextQuestions);
  }
}, [visibleQuestions]);
```

### Progress Persistence

```javascript
// Save progress to localStorage
function saveProgress(answers) {
  localStorage.setItem('quiz_progress', JSON.stringify({
    answers: sanitizeForStorage(answers),  // never store contact details on the device
    timestamp: Date.now()
  }));
}

// Restore on page load
function loadProgress() {
  const saved = localStorage.getItem('quiz_progress');
  if (saved) {
    const { answers, timestamp } = JSON.parse(saved);
    // Only restore if less than 24 hours old
    if (Date.now() - timestamp < 24 * 60 * 60 * 1000) {
      return answers;
    }
  }
  return null;
}
```

### Abandonment Recovery

```javascript
// Capture email early
const emailCaptureAt = 3; // After question 3

// On abandonment
// Set submitted = true when the quiz is completed, so finishers are not reported
// Send only for people who agreed to follow-up emails (followUpConsent). pagehide fires on
// every departure, refreshes included, so the server must wait (e.g. 1 hour), deduplicate,
// and drop the record if the person completes or resumes the quiz within that delay.
window.addEventListener('pagehide', () => {
  if (!submitted && followUpConsent && currentQuestion > emailCaptureAt && email) {
    // Trigger abandonment workflow (send as JSON so express.json() can parse it)
    const payload = new Blob([JSON.stringify({
      email,
      progress: answers,
      lastQuestion: currentQuestion
    })], { type: 'application/json' });
    navigator.sendBeacon('/api/quiz-abandoned', payload);
  }
});
```

---

## Security Considerations

### Data Protection

```javascript
// Don't store sensitive answers client-side
const sensitiveFields = ['revenue', 'employee_count', 'email', 'name', 'phone', 'company'];

function sanitizeForStorage(answers) {
  return Object.fromEntries(
    Object.entries(answers).filter(
      ([key]) => !sensitiveFields.includes(key)
    )
  );
}
```

### Rate Limiting

```javascript
// Prevent spam submissions
const rateLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 5, // 5 submissions per window
  message: 'Too many submissions, please try again later'
});

app.post('/api/submit-quiz', rateLimiter, handleSubmit);
```

### Validation

```javascript
// Server-side validation
function validateSubmission(data) {
  const errors = [];

  // Required fields
  if (!data.contact?.email || !isValidEmail(data.contact.email)) {
    errors.push('Valid email required');
  }

  // Answer validation (a missing answers object yields errors, not a crash)
  const answers = data.answers ?? {};
  questions.filter(q => shouldShowQuestion(q, answers)).forEach(q => {
    const answer = answers[q.id];
    if (!q.options) return;  // free-text questions are not scored
    if (!q.options.some(o => o.value === answer)) {
      errors.push(`Invalid answer for ${q.id}`);
    }
  });

  return errors;
}
```
