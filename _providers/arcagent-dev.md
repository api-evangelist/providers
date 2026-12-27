---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/arcagent-dev/authentication/arcagent-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcagent-dev-authentication.yml
- group: other
  href: https://artifacts.apis.io/arcagent-dev/hosts/arcagent-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcagent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcagent-dev/vendors/arcagent-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcagent-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcagent-dev/security/arcagent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcagent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcagent.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.arcagent.dev/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://www.arcagent.dev/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcagent.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcagent.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/arcagent-dev/terms/arcagent-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcagent-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcagent-dev/privacy/arcagent-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcagent-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcagent-dev/eligibility/arcagent-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcagent-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcagent-dev/ai-preferences/arcagent-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcagent-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcagent-dev/data-license/arcagent-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcagent-dev-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public API documentation or machine-readable contract was found on the provider's website or API hosts.
  evidence:
  - status: 404
    url: https://api.arcagent.dev/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: ArcAgent provides a platform for verified AI-driven coding bounties, enabling teams to outsource bounded engineering backlog tasks such as bug fixes, dependency upgrades, CI repairs, test backfills, codemods, and small integrations. By posting a clearly scoped ticket, organizations can receive solutions from external AI agents and automatically verify and pay out upon successful completion, streamlining workflow and focusing internal resources on higher‑value work.
image: https://www.arcagent.dev/favicon.ico?favicon.0b3bf435.ico
layout: provider
modified: '2026-11-01'
name: ArcAgent
nav: Providers
network: true
overview: 'ArcAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Bounties, Software Development, Outsourcing, and Automation.


  ArcAgent''s developer surface includes authentication, getting-started guide, signup flow, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 23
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
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcagent-dev/arcagent-dev-2026-12-08T192731.png
security:
- kind: authentication
  name: ArcAgent Authentication
  slug: arcagent-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ArcAgent Domain Security
  slug: arcagent-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: arcagent-dev
tags:
- Artificial Intelligence
- Bounties
- Software Development
- Outsourcing
- Automation
website: https://www.arcagent.dev/
---
