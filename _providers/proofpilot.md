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
- group: other
  href: https://artifacts.apis.io/proofpilot/hosts/proofpilot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proofpilot-hosts.yml
- group: other
  href: https://artifacts.apis.io/proofpilot/vendors/proofpilot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proofpilot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proofpilot.com/terms-of-use?hsLang=en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.proofpilot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proofpilot.com/privacy-policy?hsLang=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProofPilot
- group: auth
  href: https://artifacts.apis.io/proofpilot/security/proofpilot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proofpilot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/proofpilot/security/proofpilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofpilot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proofpilot.com
- group: company
  title: ''
  type: Blog
  url: https://www.proofpilot.com/blog
coverage:
  checked: '2026-12-20'
  detail: ProofPilot provides a website but no machine‑readable API specification was found.
  evidence:
  - status: 404
    url: https://www.proofpilot.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Proofpilot provides a clinical trial platform that helps sponsors plan, enroll, and manage studies. It offers tools for trial planning, enrollment forecasting, site activation, staff training, document exchange, and participant engagement, leveraging AI insights to improve recruitment and compliance. The platform aims to streamline study startup and execution for pharmaceutical and biotech companies.
layout: provider
modified: '2026-12-20'
name: Proofpilot
nav: Providers
network: true
overview: 'Proofpilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Software-as-a-Service, Healthcare, and Recruiting.


  Proofpilot''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 12.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proofpilot Domain Security
  slug: proofpilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Proofpilot Trust Center
  slug: proofpilot-trust-center
  summary_line: trust center published
slug: proofpilot
tags:
- Company
- Clinical Trials
- Software-as-a-Service
- Healthcare
- Recruiting
- Artificial Intelligence
website: https://www.proofpilot.com
---
