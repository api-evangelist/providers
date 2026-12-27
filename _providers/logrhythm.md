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
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/logrhythm/changelog/logrhythm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logrhythm-changelog.yml
- group: agent
  href: https://artifacts.apis.io/logrhythm/llms/logrhythm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logrhythm-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exabeam.com/legal/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://exabeam.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exabeam.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.exabeam.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Exabeam
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.exabeam.com/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://www.exabeam.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.exabeam.com/explainers/model-context-protocol/getting-started-with-mcp-in-python-sdk-tool-use-and-testing-it/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logrhythm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.exabeam.com/logrhythm-siem/
- group: other
  href: https://artifacts.apis.io/logrhythm/hosts/logrhythm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/logrhythm-hosts.yml
- group: other
  href: https://artifacts.apis.io/logrhythm/vendors/logrhythm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/logrhythm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/logrhythm/security/logrhythm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logrhythm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logrhythm.com
created: '2026-12-06'
description: Exabeam provides security log management, security information and event management (SIEM), user and entity behavior analytics (UEBA), and security orchestration, automation and response (SOAR) solutions to organizations seeking threat detection, investigation, and response capabilities. The company’s platform supports insider threat detection, compliance, and AI‑driven security operations for enterprises across multiple industries.
image: https://www.exabeam.com/wp-content/uploads/DEFAULT-Exabeam-socialshare-08.jpg
layout: provider
modified: '2026-12-06'
name: Logrhythm
nav: Providers
network: true
overview: 'Logrhythm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SIEM, UEBA, SOAR, Threat Detection, and Compliance.


  Logrhythm''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logrhythm/logrhythm-2026-12-08T225217.png
security:
- kind: domain-security
  name: Logrhythm Domain Security
  slug: logrhythm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: logrhythm
tags:
- SIEM
- UEBA
- SOAR
- Threat Detection
- Compliance
- Security Operations
website: https://logrhythm.com
---
