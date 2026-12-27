---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 3
  name: shotkiln-com Agentic Access
  operation_count: 16
  slug: shotkiln-com-agentic-access
  summary_line: 16 operations · 11 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Billing API from shotkiln-com — 1 operation(s) for billing.
  name: shotkiln-com Billing API
  phrasing_intents:
  - id: billingPortal
    intent: Open a customer billing portal
    question: How does a customer change their plan or card?
  phrasing_ops: 1
  slug: shotkiln-com-billing-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Checkout API from shotkiln-com — 1 operation(s) for checkout.
  name: shotkiln-com Checkout API
  phrasing_intents:
  - id: checkout
    intent: Start a hosted checkout for a paid plan
    question: How do I send a user to a hosted checkout to buy a paid plan?
  phrasing_ops: 1
  slug: shotkiln-com-checkout-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Keys API from shotkiln-com — 5 operation(s) for keys.
  name: shotkiln-com Keys API
  phrasing_intents:
  - id: getSigningSecret
    intent: Get the signing secret for signed OG URLs
    question: Where do I get the signing secret for signed Open Graph URLs?
  - id: rotateSigningSecret
    intent: Rotate the signing secret
    question: How do I rotate my signing secret so old signed URLs stop working?
  - id: createFreeKey
    intent: Create a free API key
    question: Can I create a free plan API key without an email?
  - id: rotateKey
    intent: Revoke and replace my API key
    question: How do I revoke my current API key and get a replacement on the same plan?
  - id: recoverKey
    intent: Recover a revoked key
    question: How do I recover a revoked key on a paid plan?
  phrasing_ops: 5
  slug: shotkiln-com-keys-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Mcp API from shotkiln-com — 1 operation(s) for mcp.
  name: shotkiln-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Send a JSON-RPC 2.0 request to the remote MCP server
    question: How do I call the remote MCP server over JSON-RPC 2.0?
  phrasing_ops: 1
  slug: shotkiln-com-mcp-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Og API from shotkiln-com — 2 operation(s) for og.
  name: shotkiln-com Og API
  phrasing_intents:
  - id: ogImageGet
    intent: Generate an Open Graph image from query parameters
    question: Can I generate an Open Graph image by passing title and site as query parameters?
  - id: ogImage
    intent: Generate an Open Graph image from a POST body
    question: How do I POST title and subtitle to generate an Open Graph image?
  - id: signOgUrl
    intent: Sign an Open Graph image URL
    question: Can I get a signed URL for an Open Graph image with an expiry?
  phrasing_ops: 3
  slug: shotkiln-com-og-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Pdf API from shotkiln-com — 1 operation(s) for pdf.
  name: shotkiln-com PDF API
  phrasing_intents:
  - id: pdfGet
    intent: Render a URL or HTML to PDF (GET)
    question: How do I turn a web page into a PDF with a GET request?
  - id: pdf
    intent: Render a URL or HTML to PDF (POST)
    question: Can I POST raw HTML to the PDF endpoint instead of a URL?
  phrasing_ops: 2
  slug: shotkiln-com-pdf-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  description: The Screenshot API from shotkiln-com — 1 operation(s) for screenshot.
  name: shotkiln-com Screenshot API
  phrasing_intents:
  - id: screenshotGet
    intent: Screenshot a page from a URL
    question: How do I get a screenshot of a web page by its URL?
  - id: screenshot
    intent: Capture a screenshot of a web page by POST
    question: How do I render a PNG or JPEG image of a public web page with a POST request?
  phrasing_ops: 2
  slug: shotkiln-com-screenshot-api
- baseURL: https://shotkiln.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Usage API from shotkiln-com — 1 operation(s) for usage.
  name: shotkiln-com Usage API
  phrasing_intents:
  - id: usage
    intent: Check my plan and usage
    question: How many screenshots have I used this month?
  phrasing_ops: 1
  slug: shotkiln-com-usage-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/shotkiln-com/capabilities/shotkiln-com-capability-edges.yml
  title: shotkiln-com Business Capability Map
  type: CapabilityMap
  url: capabilities/shotkiln-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shotkiln-com/agentic-access/shotkiln-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shotkiln-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shotkiln-com/plans/shotkiln-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shotkiln-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shotkiln-com/rules/shotkiln-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shotkiln-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shotkiln-com/json-ld/shotkiln-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shotkiln-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shotkiln-com/vocabulary/shotkiln-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shotkiln-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shotkiln-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shotkiln-com/data-model/shotkiln-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shotkiln-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shotkiln-com/authentication/shotkiln-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shotkiln-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shotkiln-com/errors/shotkiln-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shotkiln-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shotkiln-com/conformance/shotkiln-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shotkiln-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shotkiln-com/llms/shotkiln-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotkiln-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shotkiln-com/hosts/shotkiln-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shotkiln-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shotkiln-com/vendors/shotkiln-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shotkiln-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://shotkiln.com/guides/screenshot-tool-for-claude-code
- group: auth
  href: https://artifacts.apis.io/shotkiln-com/security/shotkiln-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotkiln-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotkiln.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shotkiln.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://shotkiln.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://shotkiln.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shotkiln.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shotkiln.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://shotkiln.com/contact
- group: commercial
  href: https://artifacts.apis.io/shotkiln-com/terms/shotkiln-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shotkiln-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shotkiln-com/privacy/shotkiln-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shotkiln-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shotkiln-com/eligibility/shotkiln-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shotkiln-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shotkiln-com/data-license/shotkiln-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shotkiln-com-data-license.yml
created: '2026-10-31'
description: Shotkiln provides a Screenshot API that renders any web page into PNG, PDF, or Open Graph images. It offers a simple HTTP endpoint where you send a URL and receive a rendered image, PDF, or OG image in seconds, using real browser rendering. The service includes pricing tiers, a free key, and documentation for developers, and is positioned as a tool for automating visual capture of web content.
image: https://shotkiln.com/examples/og-card.png
jsonld:
- class_count: 1
  name: Shotkiln Com Context
  property_count: 1
  slug: shotkiln-com-context
layout: provider
modified: '2026-10-31'
name: shotkiln-com
nav: Providers
network: true
overview: 'shotkiln-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Billing API, Checkout API, Keys API, and 5 more. Tagged areas include Company, Screenshots, Web, and Automation.


  The shotkiln-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  shotkiln-com''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, support, and 21 more developer resources.'
plans:
- name: shotkiln-com Plans Pricing
  plan_count: 4
  slug: shotkiln-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: shotkiln-com API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: shotkiln-com-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 57.0
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shotkiln-com/shotkiln-com-2026-11-03T143143.png
security:
- kind: authentication
  name: shotkiln-com Authentication
  slug: shotkiln-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: shotkiln-com Domain Security
  slug: shotkiln-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: shotkiln-com-create-signed-og-image
  slug: shotkiln-com-create-signed-og-image
  url: https://artifacts.apis.io/shotkiln-com/skills/shotkiln-com-create-signed-og-image.md
slug: shotkiln-com
tags:
- Company
- Screenshots
- Web
- Automation
website: https://shotkiln.com/
---
