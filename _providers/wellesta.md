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
- group: other
  href: https://artifacts.apis.io/wellesta/hosts/wellesta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wellesta-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wellesta/security/wellesta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellesta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellesta.com/
- group: company
  title: ''
  type: About
  url: https://wellesta.com/about-us.html
- group: operate
  title: ''
  type: Support
  url: https://wellesta.com/contactus.html
- group: company
  title: ''
  type: Blog
  url: https://wellesta.com/announcements.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellesta.com/privacypolicy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellesta.com/termsofuse.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wellesta-healthcare-pte-ltd
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wellesta
created: '2026-12-25'
description: Wellesta (Wellesta Holdings Pte Ltd) is a Singapore-headquartered healthcare company that provides marketing, promotion and commercial support to healthcare and pharmaceutical companies across South East Asia and India, with country operations in Singapore, Malaysia, Indonesia, the Philippines and India. Its services include market analysis, brand development, key accounts management and product supply. The company publishes no public API, developer portal or API documentation on its website.
image: https://wellesta.com/img/Wellesta%20Logo%20Green.png
layout: provider
modified: '2026-12-25'
name: Wellesta
nav: Providers
network: true
overview: 'Wellesta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmaceuticals, Commercial Services, and Marketing.


  Wellesta''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wellesta Domain Security
  slug: wellesta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wellesta
tags:
- Company
- Healthcare
- Pharmaceuticals
- Commercial Services
- Marketing
- Singapore
- Southeast Asia
website: https://wellesta.com/
---
