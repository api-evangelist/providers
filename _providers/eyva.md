---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.eyva.ai/en/blog
- group: company
  title: ''
  type: Website
  url: https://www.eyva.ai/en
- group: start
  title: ''
  type: Login
  url: https://app.eyva.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eyva.ai/terms-of-service
- group: other
  title: ''
  type: Imprint
  url: https://www.eyva.ai/en/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://de.linkedin.com/company/eyva-ai
- group: auth
  href: https://artifacts.apis.io/eyva/security/eyva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyva-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eyva/terms/eyva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eyva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eyva/eligibility/eyva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eyva-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eyva/data-license/eyva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eyva-data-license.yml
created: '2026-07-17'
description: Eyva (operated by datazeit GmbH of Cologne, Germany) is an AI-powered portfolio-intelligence platform for the beauty and personal-care industry. It unifies consumer, market, and product data so product, marketing, and R&D teams can detect emerging consumer trends across Google search, TikTok, Instagram, and product reviews, benchmark their portfolio, run gap and competitive analysis, track ingredients and claims, and develop AI-assisted product concepts. The platform bundles an AI research assistant, automated AI reporting, and data-backed product recommendations, and is used by 700+ teams at brands including Beiersdorf, Nivea, dm, BASF, Babor, and Lavera. Eyva is a portfolio company of Earlybird Venture Capital. It is a B2B SaaS delivered through a demo-led sales motion and an authenticated web application; no public developer API surface is currently published.
image: https://images.prismic.io/evya/aLx0P2GNHVfTOu6b_Feb212025Screenshot.webp?auto=format,compress&w=1200&h=630
layout: provider
modified: '2026-10-06'
name: Eyva
nav: Providers
network: true
overview: 'Eyva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Personal Care, Consumer Insights, and Market Intelligence.


  Eyva''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eyva/eyva-2026-07-25T214039.png
security:
- kind: domain-security
  name: Eyva Domain Security
  slug: eyva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eyva
tags:
- Company
- Beauty
- Personal Care
- Consumer Insights
- Market Intelligence
- Artificial Intelligence
- Product Development
- Trend Detection
- Software-as-a-Service
- Analytics
website: https://www.eyva.ai/en
---
