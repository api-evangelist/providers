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
- group: auth
  href: https://artifacts.apis.io/marit-health/security/marit-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marit-health-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/marit-health/llms/marit-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marit-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/marit-health/well-known/marit-health-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marit-health-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/marit-health/well-known/marit-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marit-health-security.txt
- group: auth
  href: https://artifacts.apis.io/marit-health/well-known/marit-health-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marit-health-api-security.txt
- group: agent
  href: https://artifacts.apis.io/marit-health/well-known/marit-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marit-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/marit-health/hosts/marit-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marit-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/marit-health/vendors/marit-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marit-health-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.marithealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marithealth.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marithealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marithealth.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.marithealth.com/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.marithealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marithealth
- group: auth
  href: https://artifacts.apis.io/marit-health/security/marit-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marit-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marit-health/security/marit-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marit-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marithealth.com/
coverage:
  checked: '2026-12-15'
  detail: The main website is a JavaScript‑rendered single‑page app with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.marithealth.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Marit Health provides an anonymous salary sharing platform for physicians and advanced practice providers. It aggregates MGMA and AMGA compensation data to offer free, community‑driven salary transparency, helping clinicians negotiate pay, understand market trends, and access comprehensive compensation information without cost.
image: https://www.marithealth.com/og-assets/opengraph-image-default.png
layout: provider
modified: '2026-12-15'
name: Marit Health
nav: Providers
network: true
overview: 'Marit Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Salary Transparency, Physicians, Community Platform, and Medical Data.


  Marit Health''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 12.1
      score: 22.0
      weight: 0.15
    base: 17.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marit Health Domain Security
  slug: marit-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marit Health Vulnerability Disclosure
  slug: marit-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: marit-health
tags:
- Healthcare
- Salary Transparency
- Physicians
- Community Platform
- Medical Data
website: https://www.marithealth.com/
---
