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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.thanksben.com
- group: operate
  title: ''
  type: Support
  url: https://help.thanksben.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.thanksben.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thanksben.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thanksben.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thanksben.com/app-privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thanksben
- group: auth
  href: https://artifacts.apis.io/ben/well-known/ben-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ben-security.txt
- group: agent
  href: https://artifacts.apis.io/ben/well-known/ben-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ben-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ben/security/ben-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ben-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://thanksben.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/ben/security/ben-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ben-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ben/security/ben-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ben-trust-center.yml
- group: other
  href: https://artifacts.apis.io/ben/privacy/ben-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ben-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ben/compliance/ben-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ben-compliance.yml
- group: other
  href: https://artifacts.apis.io/ben/eligibility/ben-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ben-eligibility.yml
created: '2026-07-17'
description: Ben (thanksben.com) is an AI-native global employee benefits and rewards platform for enterprises. It unifies benefits eligibility rules, policy configuration, employee enrollment and access, spend and compliance dashboards, and rewards/recognition into a single system spanning 140+ countries, replacing fragmented regional benefits tooling. Customers include Moet, Henkel, Virgin, Zalando, Deliveroo, and Octopus Energy. Ben is backed by Seedcamp and was added to the API Evangelist network as a portfolio company; it publishes no public developer API today, so this profile captures the company's identity and its public security and trust surface (RFC 9116 security.txt, a Vanta-hosted Trust Center, and probed domain security).
image: https://avatars.githubusercontent.com/u/61159958?v=4
layout: provider
modified: '2026-07-18'
name: Ben
nav: Providers
network: true
overview: 'Ben is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Human Resources, Rewards and Recognition, and Global Benefits.


  Ben''s developer surface includes support, engineering blog, pricing, and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ben/ben-2026-07-25T202722.png
security:
- kind: domain-security
  name: Ben Domain Security
  slug: ben-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ben Vulnerability Disclosure
  slug: ben-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ben Trust Center
  slug: ben-trust-center
  summary_line: trust center published
slug: ben
tags:
- Company
- Employee Benefits
- Human Resources
- Rewards and Recognition
- Global Benefits
- Employee Experience
- Compliance
website: https://www.thanksben.com
---
