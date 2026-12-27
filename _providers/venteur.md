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
  href: https://artifacts.apis.io/venteur/hosts/venteur-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/venteur-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.venteur.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venteur.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/venteur
- group: auth
  href: https://artifacts.apis.io/venteur/security/venteur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venteur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.venteur.com/
- group: start
  title: ''
  type: Login
  url: https://app.venteur.co/
coverage:
  checked: '2026-12-24'
  detail: www.venteur.com is now a single wind-down notice saying Venteur has closed its doors, and it links to no developer docs, API reference or contract; the probed api.venteur.com, api.venteur.co, developers.venteur.co and docs.venteur.co(m) hosts do not resolve, venteur.com/mcp answers 403 to both the probe and its control, and the github.com/venteur org lists no public repos.
  evidence:
  - status: 200
    url: https://www.venteur.com/
  - status: 403
    url: https://venteur.com/mcp
  - status: 200
    url: https://app.venteur.co/
  - note: DNS does not resolve
    status: 0
    url: https://api.venteur.com/
  - note: DNS does not resolve
    status: 0
    url: https://docs.venteur.co/
  reason: defunct
  state: none
created: '2026-12-24'
description: Venteur, Inc. was a US health benefits company that operated as an ICHRA (Individual Coverage Health Reimbursement Arrangement) administrator, giving employers AI-driven tools to offer cost-effective, personalized individual health insurance benefits to employees. Its website, www.venteur.com, now states that Venteur has closed its doors and wound down operations after five years, asking former account holders to retrieve their records before account access ended on July 1.
image: https://www.venteur.com/venteur.svg
layout: provider
modified: '2026-12-24'
name: Venteur
nav: Providers
network: true
overview: Venteur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Employee Benefits, ICHRA, and HR Benefits.
random_paper: 17
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venteur Domain Security
  slug: venteur-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: venteur
tags:
- Company
- Health Insurance
- Employee Benefits
- ICHRA
- HR Benefits
- Insurtech
- Defunct
website: https://www.venteur.com/
---
