---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tjmlabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tjmlabs/plans/tjmlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tjmlabs-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tjmlabs.com/security/
- group: other
  href: https://artifacts.apis.io/tjmlabs/hosts/tjmlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tjmlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/tjmlabs/vendors/tjmlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tjmlabs-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tjmlabs.com/security/
- group: other
  title: ''
  type: Leadership
  url: https://tjmlabs.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tjmlabs
- group: auth
  href: https://artifacts.apis.io/tjmlabs/security/tjmlabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tjmlabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tjmlabs/security/tjmlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tjmlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tjmlabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://tjmlabs.com/about-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://tjmlabs.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tjmlabs.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tjmlabs.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://tjmlabs.com/blog/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://tjmlabs.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TJM Labs provides AI-powered voice automation solutions for pharmacies, enabling bots to handle refill requests, prescription management, and patient interactions directly within existing pharmacy management systems without requiring API integrations. Their platform offers custom bots, data entry bots, provider portals, voice AI, vaccine bots, and Med Sync services, aiming to improve efficiency, reduce errors, and ensure HIPAA compliance across community, specialty, long‑term care, and retail pharmacy settings.
image: https://tjmlabs.com/images/og-default.png
layout: provider
modified: '2026-12-23'
name: TJM Labs
nav: Providers
network: true
overview: 'TJM Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy, Artificial Intelligence, Voice Automation, Healthcare, and Software-as-a-Service.


  TJM Labs'' developer surface includes documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: TJM Labs Plans Pricing
  plan_count: 6
  slug: tjmlabs-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TJM Labs Domain Security
  slug: tjmlabs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: TJM Labs Trust Center
  slug: tjmlabs-trust-center
  summary_line: SOC 2, HIPAA
slug: tjmlabs
tags:
- Pharmacy
- Artificial Intelligence
- Voice Automation
- Healthcare
- Software-as-a-Service
website: https://tjmlabs.com
---
