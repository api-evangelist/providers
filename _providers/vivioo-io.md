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
    agent_card: flavored
    agent_skills: partial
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Vivioo platform, providing test code generation and agent execution endpoints.
  name: Vivioo API
  slug: vivioo-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://vivioo.io/security
- group: agent
  href: https://artifacts.apis.io/vivioo-io/llms/vivioo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vivioo-io-llms.txt
- group: other
  href: https://artifacts.apis.io/vivioo-io/a2a/vivioo-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vivioo-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/vivioo-io/well-known/vivioo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vivioo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/vivioo-io/well-known/vivioo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vivioo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vivioo-io/hosts/vivioo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vivioo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vivioo-io/vendors/vivioo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vivioo-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viviooio
- group: auth
  href: https://artifacts.apis.io/vivioo-io/security/vivioo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vivioo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vivioo-io/security/vivioo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivioo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vivioo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vivioo.io/guides
- group: company
  title: ''
  type: Blog
  url: https://vivioo.io/journal
- group: company
  title: ''
  type: About
  url: https://vivioo.io/about-vivienne
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vivioo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vivioo.io/privacy
- group: commercial
  href: https://artifacts.apis.io/vivioo-io/terms/vivioo-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vivioo-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vivioo-io/privacy/vivioo-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vivioo-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vivioo-io/eligibility/vivioo-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vivioo-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vivioo-io/ai-preferences/vivioo-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vivioo-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vivioo-io/data-license/vivioo-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vivioo-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/viviooio/openclaw-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/viviooio/hermes-skills
created: '2026-10-30'
description: Vivioo.io provides a platform for testing AI agents on harmless tasks, ensuring they ask for permission before acting. The service offers a simple web interface where users can generate test codes, run agents like Claude, ChatGPT, and others through predefined errands, and receive detailed proof of behavior. It emphasizes privacy, transparency, and ethical AI interactions, with no sign‑up required and no collection of personal data.
image: https://vivioo.io/opengraph-image?64f98004b3831177
layout: provider
modified: '2026-10-30'
name: vivioo-io
nav: Providers
network: true
overview: 'vivioo-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Ethics, Testing, and Privacy.


  vivioo-io''s developer surface includes documentation, engineering blog, and 21 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 19.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/vivioo-io/vivioo-io-2026-11-03T145908.png
security:
- kind: domain-security
  name: vivioo-io Domain Security
  slug: vivioo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: vivioo-io Vulnerability Disclosure
  slug: vivioo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vivioo-io
tags:
- Company
- Artificial Intelligence
- Ethics
- Testing
- Privacy
website: https://vivioo.io/
---
