---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/assertion-ai-com/hosts/assertion-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assertion-ai-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://assertion-ai.com/security
- group: auth
  href: https://artifacts.apis.io/assertion-ai-com/security/assertion-ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assertion-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assertion-ai-com/security/assertion-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assertion-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assertion-ai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://assertion-ai.com/install
- group: operate
  title: ''
  type: Support
  url: mailto:support@assertion-ai.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Assertion-AI/assertion
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assertion-ai.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assertion-ai.com/terms.html
- group: commercial
  href: https://artifacts.apis.io/assertion-ai-com/terms/assertion-ai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assertion-ai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assertion-ai-com/privacy/assertion-ai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assertion-ai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assertion-ai-com/eligibility/assertion-ai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assertion-ai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assertion-ai-com/ai-preferences/assertion-ai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assertion-ai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assertion-ai-com/data-license/assertion-ai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assertion-ai-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No public developer program or API documentation was found on the company's website.
  evidence:
  - status: 200
    url: https://assertion-ai.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Assertion AI provides a shared memory platform for AI coding agents such as Claude Code, Cursor, and Codex, enabling every session to build on prior team decisions, experiments, and insights. The service offers a free starter tier and an optional agent with no compaction and half the price, aiming to boost productivity and reduce duplicated effort across development teams.
image: https://www.assertion-ai.com/assets/og-agent.png
layout: provider
modified: '2026-11-01'
name: Assertion AI
nav: Providers
network: true
overview: 'Assertion AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Collaboration, LLM, and Productivity.


  Assertion AI''s developer surface includes getting-started guide, support, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assertion-ai-com/assertion-ai-com-2026-12-08T193035.png
security:
- kind: authentication
  name: Assertion AI Authentication
  slug: assertion-ai-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Assertion AI Domain Security
  slug: assertion-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Assertion AI Vulnerability Disclosure
  slug: assertion-ai-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: assertion-ai-com
tags:
- Artificial Intelligence
- Memory
- Collaboration
- LLM
- Productivity
website: https://assertion-ai.com/
---
