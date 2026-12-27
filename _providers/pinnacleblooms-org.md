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
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/well-known/pinnacleblooms-org-pinnacleblooms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pinnacleblooms-org-pinnacleblooms-security.txt
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/security/pinnacleblooms-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pinnacleblooms-org-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pinnacleblooms-org/llms/pinnacleblooms-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinnacleblooms-org-llms.txt
- group: other
  href: https://artifacts.apis.io/pinnacleblooms-org/a2a/pinnacleblooms-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pinnacleblooms-org-a2a.yml
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/well-known/pinnacleblooms-org-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pinnacleblooms-org-www-security.txt
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/well-known/pinnacleblooms-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pinnacleblooms-org-security.txt
- group: agent
  href: https://artifacts.apis.io/pinnacleblooms-org/well-known/pinnacleblooms-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinnacleblooms-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinnacleblooms-org/hosts/pinnacleblooms-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinnacleblooms-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinnacleblooms-org/vendors/pinnacleblooms-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinnacleblooms-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pinnacleblooms.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pinnacleblooms.org/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.pinnacleblooms.org/leadership
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/security/pinnacleblooms-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pinnacleblooms-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pinnacleblooms-org/security/pinnacleblooms-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinnacleblooms-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinnacleblooms.org/
coverage:
  checked: '2026-11-21'
  detail: Pinnacle Blooms Network provides therapy services and has no public API documentation.
  evidence:
  - status: 200
    url: https://www.pinnacleblooms.org/
  reason: not-a-software-company
  state: none
created: '2026-11-21'
description: 'Pinnacle Blooms Network is a unit of Bharath Healthcare Laboratories Pvt. Ltd., operating the world’s #1 Autism Therapy Centres Network. It provides a range of services including autism, speech, occupational, ABA, and special education therapies across 100+ centers in India and abroad, aiming to empower millions of children and families with proven improvement rates. The organization also offers research, training, and franchising opportunities, and maintains a strong focus on community support and compliance.'
image: https://www.pinnacleblooms.org/media/image/pinnacle-emblem-500.jpg
layout: provider
modified: '2026-11-21'
name: Pinnacle Blooms Network
nav: Providers
network: true
overview: Pinnacle Blooms Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autism, Therapy, Healthcare, India, and Education.
random_paper: 27
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pinnacle Blooms Network Domain Security
  slug: pinnacleblooms-org-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pinnacle Blooms Network Vulnerability Disclosure
  slug: pinnacleblooms-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pinnacleblooms-org
tags:
- Autism
- Therapy
- Healthcare
- India
- Education
website: https://pinnacleblooms.org/
---
