---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-to-machine REST API for ingesting Product Detail Pages (by Amazon ASIN or by caller-supplied id), submitting standalone images for asynchronous Visual AI scoring, retrieving PDP and image scor
  name: Vizit Public API
  slug: public-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/vizit/security/vizit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vizit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vizit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vizit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vizit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vizit.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vizit.com/guides/overview
- group: operate
  title: ''
  type: Support
  url: https://help.vizit.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.vizit.com/vizit/directories
- group: company
  title: ''
  type: Blog
  url: https://www.vizit.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.vizit.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.vizit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vizit.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vizit.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vizit.com/
- group: company
  title: ''
  type: Careers
  url: https://www.vizit.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.vizit.com/press
- group: company
  title: ''
  type: Partners
  url: https://www.vizit.com/partners
- group: other
  title: ''
  type: Company
  url: https://www.vizit.com/company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vizitlabs/
- group: other
  title: ''
  type: Forge
  url: https://forgeglobal.com/vizit_stock/
- group: auth
  href: https://artifacts.apis.io/vizit/authentication/vizit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vizit-authentication.yml
- group: design
  href: https://artifacts.apis.io/vizit/conventions/vizit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vizit-conventions.yml
- group: design
  href: https://artifacts.apis.io/vizit/conventions/vizit-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vizit-conventions.yml
- group: design
  href: https://artifacts.apis.io/vizit/errors/vizit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vizit-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/vizit/rate-limits/vizit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vizit-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vizit/lifecycle/vizit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vizit-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/vizit/sandbox/vizit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vizit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vizit/conformance/vizit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vizit-conformance.yml
- group: design
  href: https://artifacts.apis.io/vizit/data-model/vizit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vizit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vizit/mcp/vizit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vizit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vizit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vizit/llms/vizit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vizit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vizit/terms/vizit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vizit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vizit/privacy/vizit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vizit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vizit/eligibility/vizit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vizit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vizit/ai-preferences/vizit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vizit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vizit/data-license/vizit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vizit-data-license.yml
created: '2026-08-02'
description: Vizit (Vizit Labs, Inc.) is a Boston-based Visual AI company whose platform predicts, measures, optimizes and monitors the effectiveness of ecommerce visual content. Its patented Audience Lens technology decomposes every image into thousands of visual components and scores it against deep-learning models trained to simulate the visual preferences of specific consumer audiences, so brands can tell which hero and carousel images will convert on the digital shelf. The Vizit Public API is a machine-to-machine REST API at ext.vizit.com that lets partners and brands ingest Product Detail Pages by Amazon ASIN or by their own product identifiers, submit standalone images for scoring, retrieve listing and image scores (including GS1 hero sub-scores and the agent-ready / mobile-ready shopper-clarity flags), request Spark Ideas and Spark Images generative variations, and queue bulk CSV exports of an organization's PDP and image scores.
image: https://www.vizit.com/img/logo.svg
layout: provider
modified: '2026-08-02'
name: Vizit
nav: Providers
network: true
overview: 'Vizit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual AI, E-Commerce, Digital Shelf, and Image Analytics.


  Vizit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 5
  name: Vizit Rate Limits
  slug: vizit-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vizit/vizit-2026-09-02T170149.png
security:
- kind: authentication
  name: Vizit Authentication
  slug: vizit-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Vizit Domain Security
  slug: vizit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Bulk export an organization's scores
  slug: vizit-export-scores
  url: https://artifacts.apis.io/vizit/skills/vizit-export-scores.md
- name: Score an image and request Spark improvements
  slug: vizit-improve-an-image-with-spark
  url: https://artifacts.apis.io/vizit/skills/vizit-improve-an-image-with-spark.md
- name: Score an Amazon listing by ASIN
  slug: vizit-score-an-amazon-listing
  url: https://artifacts.apis.io/vizit/skills/vizit-score-an-amazon-listing.md
- name: Score a product detail page from your own images
  slug: vizit-score-your-own-pdp
  url: https://artifacts.apis.io/vizit/skills/vizit-score-your-own-pdp.md
slug: vizit
tags:
- Company
- Visual AI
- E-Commerce
- Digital Shelf
- Image Analytics
- Content Effectiveness
- Retail Media
- Product Detail Pages
- Machine Learning
- Generative AI
website: https://www.vizit.com/
---
