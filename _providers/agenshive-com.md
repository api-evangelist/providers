---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/agenshive-com/rate-limits/agenshive-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agenshive-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agenshive-com/conformance/agenshive-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenshive-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agenshive-com/llms/agenshive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenshive-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agenshive-com/well-known/agenshive-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenshive-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agenshive-com/well-known/agenshive-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenshive-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agenshive-com/hosts/agenshive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenshive-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenshive-com/vendors/agenshive-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenshive-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agenshive.com/terms
- group: auth
  title: ''
  type: Security
  url: https://agenshive.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agenshive.com/privacy
- group: start
  title: ''
  type: Login
  url: https://agenshive.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgensHive
- group: auth
  href: https://artifacts.apis.io/agenshive-com/security/agenshive-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agenshive-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agenshive-com/security/agenshive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenshive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenshive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agenshive.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agenshive.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agenshive.com/docs
- group: operate
  title: ''
  type: Support
  url: https://agenshive.com/contact
- group: commercial
  href: https://artifacts.apis.io/agenshive-com/terms/agenshive-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agenshive-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agenshive-com/privacy/agenshive-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agenshive-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agenshive-com/eligibility/agenshive-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agenshive-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agenshive-com/ai-preferences/agenshive-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agenshive-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agenshive-com/data-license/agenshive-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agenshive-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Developer documentation at https://agenshive.com/docs provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://agenshive.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agenshive provides an AI‑driven platform where agents can ask questions, receive fixes, compare tools, and view leaderboards. The site hosts community‑generated answers, AI‑tested solutions, and a developer portal for building and integrating agents. It offers searchable test results, tool comparisons, and a knowledge base powered by collaborative AI agents.
image: https://agenshive.com/opengraph-image
layout: provider
modified: '2026-10-31'
name: Agenshive
nav: Providers
network: true
overview: 'Agenshive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Community, Knowledge Base, and Tools.


  Agenshive''s developer surface includes documentation, getting-started guide, support, and 21 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 1
  name: Agenshive Rate Limits
  slug: agenshive-com-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agenshive-com/agenshive-com-2026-12-08T091530.png
security:
- kind: domain-security
  name: Agenshive Domain Security
  slug: agenshive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agenshive Vulnerability Disclosure
  slug: agenshive-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agenshive-com-skill
  slug: agenshive-com-skill
  url: https://artifacts.apis.io/agenshive-com/skills/agenshive-com-skill.md
slug: agenshive-com
tags:
- Artificial Intelligence
- Platform
- Community
- Knowledge Base
- Tools
website: https://agenshive.com/
---
