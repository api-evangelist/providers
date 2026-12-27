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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 10.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.findoctave.com/blog
- group: auth
  href: https://artifacts.apis.io/findoctave/security/findoctave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findoctave-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/findoctave/well-known/findoctave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findoctave-well-known.yml
- group: agent
  href: https://artifacts.apis.io/findoctave/llms/findoctave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findoctave-llms.txt
- group: company
  title: ''
  type: Website
  url: https://findoctave.com
- group: company
  title: ''
  type: About
  url: https://www.findoctave.com/about
- group: company
  title: ''
  type: Blog
  url: https://blog.findoctave.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.findoctave.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findoctave.com/insurance
- group: start
  title: ''
  type: Login
  url: https://my.findoctave.com/portal
- group: operate
  title: ''
  type: Support
  url: https://www.findoctave.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findoctave.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findoctave.com/privacy
- group: commercial
  href: https://artifacts.apis.io/findoctave/terms/findoctave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/findoctave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/findoctave/privacy/findoctave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/findoctave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/findoctave/eligibility/findoctave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/findoctave-eligibility.yml
created: '2026-07-17'
description: Findoctave (operating as Octave) is a mental health care provider offering virtual and in-person therapy across 20+ U.S. states. Services include individual, couples, and family therapy, DBT, and specialized centers of excellence for perinatal and postpartum health, LGBTQIA+ (queer resiliency), trauma, and women's emotional health. Octave is in-network with major insurers (Aetna, Blue Shield of California, BCBS plans, Health Net, and others) and publishes a therapist directory, cost calculator, and getting-started flow through its consumer website. Surfaced as a portfolio company of Felicis and added to the API Evangelist network; Octave exposes no public developer API, so this profile is a company identity record rather than an API listing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/findoctave.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.findoctave.com over HTTP; 5 tools listed.
  name: Findoctave MCP Server
  slug: findoctave
modified: '2026-10-06'
name: Findoctave
nav: Providers
network: true
overview: 'Findoctave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Therapy, and Telehealth.


  Findoctave''s developer surface includes engineering blog, getting-started guide, pricing, support, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/findoctave/findoctave-2026-07-25T214516.png
security:
- kind: domain-security
  name: Findoctave Domain Security
  slug: findoctave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: findoctave
tags:
- Company
- Mental Health
- Healthcare
- Therapy
- Telehealth
- Behavioral Health
website: https://findoctave.com
---
