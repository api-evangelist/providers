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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rynse provides fleet washing APIs documented at the developer portal.
  name: Rynse API
  slug: rynse-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rynse/llms/rynse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rynse-llms.txt
- group: other
  href: https://artifacts.apis.io/rynse/a2a/rynse-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rynse-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rynse/well-known/rynse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rynse-well-known.yml
- group: other
  href: https://artifacts.apis.io/rynse/hosts/rynse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rynse-hosts.yml
- group: other
  href: https://artifacts.apis.io/rynse/vendors/rynse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rynse-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gorynse.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gorynse.com/rynse-web/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gorynse.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gorynse
- group: auth
  href: https://artifacts.apis.io/rynse/security/rynse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rynse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rynse/security/rynse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rynse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gorynse.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gorynse.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.v2.gorynse.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gorynse.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gorynse.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/rynse/terms/rynse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rynse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rynse/privacy/rynse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rynse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rynse/eligibility/rynse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rynse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rynse/data-license/rynse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rynse-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gorynse.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gorynse.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-29'
  detail: Documentation is provided as markdown pages without a published OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.gorynse.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Rynse provides a comprehensive fleet washing and vehicle care platform that connects fleet managers with a nationwide network of mobile and brick‑and‑mortar wash providers. The solution offers centralized billing, spend controls, fraud monitoring, and real‑time vehicle activity tracking, plus additional services such as fuel, EV charging, and maintenance, serving public and private sector fleets across the United States.
layout: provider
modified: '2026-10-29'
name: Rynse
nav: Providers
network: true
overview: 'Rynse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Washing, Vehicle Care, and Software-as-a-Service.


  Rynse''s developer surface includes getting-started guide, documentation, engineering blog, and 19 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rynse/rynse-2026-11-03T142616.png
security:
- kind: domain-security
  name: Rynse Domain Security
  slug: rynse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rynse Vulnerability Disclosure
  slug: rynse-vulnerability-disclosure
  summary_line: no policy recorded
slug: rynse
tags:
- Company
- Fleet Management
- Washing
- Vehicle Care
- Software-as-a-Service
website: https://www.gorynse.com/
---
