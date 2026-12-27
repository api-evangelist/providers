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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/juulal/llms/juulal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juulal-llms.txt
- group: agent
  href: https://artifacts.apis.io/juulal/well-known/juulal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juulal-well-known.yml
- group: other
  href: https://artifacts.apis.io/juulal/vendors/juulal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/juulal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juul.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.juul.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juul.com/privacy/privacy-notice
- group: start
  title: ''
  type: Login
  url: https://www.juul.com/signin
- group: company
  title: ''
  type: Website
  url: https://juul.com
- group: other
  href: https://artifacts.apis.io/juulal/hosts/juulal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/juulal-hosts.yml
- group: auth
  href: https://artifacts.apis.io/juulal/security/juulal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juulal-domain-security.yml
coverage:
  checked: '2026-12-19'
  detail: The provider's website and API hosts return HTML shells for spec URLs, and rendering is unavailable, so no accessible API documentation.
  evidence:
  - status: 200
    url: https://app.juul.com/openapi.json
  - status: 403
    url: https://juul.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Juulal is a technology company focused on delivering innovative solutions in the digital health space. The firm aims to integrate advanced analytics and user-friendly platforms to improve health outcomes and streamline data management for both consumers and healthcare providers. While detailed public information is limited, Juulal positions itself as a forward-thinking player in the emerging health tech market, emphasizing privacy, security, and scalability in its offerings.
layout: provider
modified: '2026-12-05'
name: Juulal
nav: Providers
network: true
overview: 'Juulal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Health, Analytics, and Data Management.


  Juulal''s developer surface includes support and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juulal/juulal-2026-12-08T222242.png
security:
- kind: domain-security
  name: Juulal Domain Security
  slug: juulal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: juulal
tags:
- Company
- Health Tech
- Digital Health
- Analytics
- Data Management
website: https://juul.com
---
