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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/healthkey/plans/healthkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/healthkey/changelog/healthkey-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/healthkey-changelog.yml
- group: auth
  href: https://artifacts.apis.io/healthkey/security/healthkey-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/healthkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthkey/well-known/healthkey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healthkey-security.txt
- group: agent
  href: https://artifacts.apis.io/healthkey/well-known/healthkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthkey/hosts/healthkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthkey-hosts.yml
- group: build
  href: https://artifacts.apis.io/healthkey/integrations/healthkey-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/healthkey-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/healthkey/vendors/healthkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthkey-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gethealthkey.com/getting-started/6Sr5TF2WHGnLqXyfgfn3D2/how-do-i-integrate-healthkey-with-my-ehr/6Sr5TF2WHJ792mZeXHJzjH
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gethealthkey
- group: auth
  href: https://artifacts.apis.io/healthkey/security/healthkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthkey/security/healthkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gethealthkey.com/
- group: company
  title: ''
  type: Blog
  url: https://gethealthkey.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gethealthkey.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://hk.gethealthkey.com
- group: operate
  title: ''
  type: Support
  url: https://help.gethealthkey.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gethealthkey.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethealthkey.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gethealthkey/
- group: other
  title: ''
  type: X
  url: https://x.com/HealthKey_HK
- group: company
  title: ''
  type: Careers
  url: https://careersathealthkey.notion.site
created: '2026-12-16'
description: HealthKey (gethealthkey.com) provides AI-powered patient identification for clinical trial sites. It connects to a site's electronic health record (EHR) in a HIPAA compliant way, encodes each trial's eligibility criteria, scans patient charts with AI, and emails research teams daily matches with supporting evidence from the record so clinical research coordinators review fewer charts, reduce screen failures and enroll more patients. Backed by Y Combinator.
image: https://gethealthkey.com/og.jpg
layout: provider
modified: '2026-12-16'
name: HealthKey
nav: Providers
network: true
overview: 'HealthKey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Artificial Intelligence, and Electronic Health Records.


  HealthKey''s developer surface includes changelog, getting-started guide, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: HealthKey Plans Pricing
  plan_count: 1
  slug: healthkey-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: HealthKey Rate Limits
  slug: healthkey-rate-limits
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HealthKey Domain Security
  slug: healthkey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HealthKey Vulnerability Disclosure
  slug: healthkey-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: healthkey
tags:
- Company
- Healthcare
- Clinical Trials
- Artificial Intelligence
- Electronic Health Records
- Patient Recruitment
- HIPAA
website: https://gethealthkey.com/
---
