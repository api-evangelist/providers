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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://backhq.com
- group: other
  title: ''
  type: Product
  url: https://backhq.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://backhq.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://backhq.com/integrations
- group: start
  title: ''
  type: Login
  url: https://app.back.ee/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backhq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backhq.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://backhq.com/security
- group: auth
  href: https://artifacts.apis.io/back/security/back-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/back-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/back/security/back-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/back-vulnerability-disclosure.yml
created: '2026-07-17'
description: Back is a Berlin-based employee experience and internal service platform that gives HR, IT, Finance, and Office teams one place to receive, automate, and resolve employee requests. It brings conversations from Slack, Microsoft Teams, and email into a single shared inbox, answers common questions with a self-service knowledge chatbot, and automates lifecycle journeys such as onboarding, offboarding, and leave with approvals, forms, and integrations. Founded in 2018 and backed by Point Nine and Seedcamp, Back is used by companies including Loom, Netlify, Choco, Pleo, Marley Spoon, and Statista. This profile was surfaced as a VC portfolio company and enriched by the API Evangelist pipeline; Back offers an API for custom integrations on select plans, but publishes no public developer portal, OpenAPI, or reference at time of enrichment.
image: https://assets.website-files.com/5f44adbdbb358d055be26c21/613a22c3241bf1ff8c039d1f_back-og.png
layout: provider
modified: '2026-07-18'
name: Back
nav: Providers
network: true
overview: 'Back is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Experience, Human Resources, Help Desk, and Internal Support.


  Back''s developer surface includes pricing and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.8
      score: 21.3
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/back/back-2026-08-07T174748.png
security:
- kind: domain-security
  name: Back Domain Security
  slug: back-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Back Vulnerability Disclosure
  slug: back-vulnerability-disclosure
  summary_line: contact published
slug: back
tags:
- Company
- Employee Experience
- Human Resources
- Help Desk
- Internal Support
- Workflow Automation
- Knowledge Base
- Onboarding
website: https://backhq.com
---
