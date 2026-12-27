---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Website
  url: https://medely.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.medely.com
- group: operate
  title: ''
  type: Support
  url: https://help.medely.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.medely.com
- group: start
  title: ''
  type: Login
  url: https://medely.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medely.com/professional_terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medely.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/medely/security/medely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medely-domain-security.yml
- group: other
  href: https://artifacts.apis.io/medely/privacy/medely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medely-privacy-policy.yml
created: '2026-07-17'
description: Medely is a healthcare workforce orchestration platform and staffing marketplace that connects healthcare facilities with a network of qualified nurses and allied health professionals. What began as a marketplace to match facilities with per-diem talent has grown into a full workforce management platform, helping hospitals, surgery centers, skilled nursing facilities, and other providers fill open and per-diem shifts, support their core clinical teams, and maintain high-quality patient care. Medely offers credentialing, scheduling, and flexible workforce management tools, and holds the Joint Commission's Gold Seal of Approval for its staffing services. The company is backed by General Catalyst and Wing Venture Capital. Medely does not currently operate a public developer program or documented API; its GraphQL backend at api.medely.com powers the first-party web and mobile applications only.
image: https://images.prismic.io/medely/6596d0c3531ac2845a271f45_Meta-Image-medely-site-facility.png?auto=format,compress
layout: provider
modified: '2026-07-20'
name: Medely
nav: Providers
network: true
overview: 'Medely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Staffing, Workforce Management, and Marketplace.


  Medely''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medely/medely-2026-08-07T172323.png
security:
- kind: domain-security
  name: Medely Domain Security
  slug: medely-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medely
tags:
- Company
- Healthcare
- Staffing
- Workforce Management
- Marketplace
- Nursing
- Per Diem
- Health
website: https://medely.com/
---
