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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ChargeZen provides payment processing APIs documented at https://chargezen.com/docs/spark/api/endpoints
  name: ChargeZen API
  slug: chargezen-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/chargezen-com/hosts/chargezen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargezen-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://chargezen.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chargezen.com/terms
- group: operate
  title: ''
  type: Support
  url: https://chargezen.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://chargezen.com/status
- group: auth
  title: ''
  type: Security
  url: https://chargezen.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chargezen.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://chargezen.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chargezen
- group: docs
  title: ''
  type: Documentation
  url: https://chargezen.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chargezen.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://chargezen.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://chargezen.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://chargezen.com/subscriptions/getting-started
- group: auth
  href: https://artifacts.apis.io/chargezen-com/security/chargezen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargezen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chargezen.com/
- group: commercial
  href: https://artifacts.apis.io/chargezen-com/terms/chargezen-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargezen-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargezen-com/privacy/chargezen-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargezen-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargezen-com/compliance/chargezen-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chargezen-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/chargezen-com/eligibility/chargezen-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargezen-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chargezen-com/ai-preferences/chargezen-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chargezen-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chargezen-com/data-license/chargezen-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chargezen-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chargezen/chargezen-mcp-claude-code-starter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chargezen/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chargezen/claude-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chargezen.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-29'
  detail: OpenAPI spec not found at https://api.chargezen.com/openapi.json (HTTP 0)
  evidence:
  - status: 0
    url: https://api.chargezen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 'chargezen-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://chargezen.com/og-default.png
layout: provider
modified: '2026-10-29'
name: chargezen-com
nav: Providers
network: true
overview: 'chargezen-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  chargezen-com''s developer surface includes support, pricing, documentation, changelog, engineering blog, getting-started guide, and 20 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 55.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chargezen-com/chargezen-com-2026-11-03T124016.png
security:
- kind: domain-security
  name: chargezen-com Domain Security
  slug: chargezen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chargezen-com
tags:
- Company
website: https://chargezen.com/
---
