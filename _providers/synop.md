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
  url: https://synop.ai
- group: company
  title: ''
  type: Blog
  url: https://www.synop.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.synop.ai/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synop.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synop.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synop-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.synop.ai
- group: design
  href: https://artifacts.apis.io/synop/lifecycle/synop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synop-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/synop/security/synop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/synop-trust-center.yml
- group: auth
  title: SOC 2 Type 2, GDPR
  type: Compliance
  url: https://www.synop.ai/security
- group: auth
  href: https://artifacts.apis.io/synop/security/synop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/synop/terms/synop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synop/privacy/synop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synop/compliance/synop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/synop-compliance.yml
- group: other
  href: https://artifacts.apis.io/synop/eligibility/synop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synop-eligibility.yml
created: '2026-07-17'
description: Synop is a software platform for commercial electric vehicle fleet charging and energy management, describing itself as "the operating system for commercial EV fleets." Its hardware- and software-agnostic platform integrates vehicles, chargers, and the grid across the U.S. and Europe, spanning charge management (remote charger control, real-time alerts, EVSE interoperability across 100+ charging station models), energy management (AI-based load and time-of-use optimization, curtailment, demand response, and vehicle-to-grid events), vehicle management (state-of-charge and efficiency via telematics), payment management (billing, driver reimbursement, and transaction reporting), utility management, and SynopLink edge connectivity for site-level operations. Synop cites 500+ MWh under management across 800+ commercial depots. Its API integrations surface live time-of-use rate data and export reimbursement data to accounting and expense systems, though the developer documentation
  is a password-gated ReadMe admin guide rather than a public developer portal.
image: https://cdn.prod.website-files.com/63729aa3d8efde0bf7b4ccfb/63729cefd8efdeaf68b4f12b_synop_logo.svg
layout: provider
modified: '2026-07-21'
name: Synop
nav: Providers
network: true
overview: 'Synop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Fleet Management, and Energy Management.


  Synop''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 13.2
      score: 11.1
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synop/synop-2026-09-02T161506.png
security:
- kind: domain-security
  name: Synop Domain Security
  slug: synop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Synop Trust Center
  slug: synop-trust-center
  summary_line: SOC 2, GDPR
slug: synop
tags:
- Company
- Electric Vehicles
- EV Charging
- Fleet Management
- Energy Management
- Vehicle-to-Grid
- Smart Charging
- Sustainability
- Telematics
- Utilities
website: https://synop.ai
---
