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
- group: other
  href: https://artifacts.apis.io/livejournal/hosts/livejournal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livejournal-hosts.yml
- group: build
  href: https://artifacts.apis.io/livejournal/packages/livejournal-packages.yml
  title: ''
  type: SDKs
  url: packages/livejournal-packages.yml
- group: build
  href: https://artifacts.apis.io/livejournal/packages/livejournal-packages.yml
  title: ''
  type: Packages
  url: packages/livejournal-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.livejournal.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.livejournal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.livejournal.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.livejournal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.livejournal.com/
- group: auth
  href: https://artifacts.apis.io/livejournal/security/livejournal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livejournal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livejournal.com/
- group: operate
  title: ''
  type: Support
  url: https://www.livejournal.com/support/
- group: company
  title: ''
  type: About
  url: https://www.livejournal.com/about_livejournal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livejournal.com/legal/privacy.bml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livejournal.com/legal/tos-en.bml
- group: commercial
  href: https://artifacts.apis.io/livejournal/terms/livejournal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/livejournal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/livejournal/privacy/livejournal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livejournal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/livejournal/eligibility/livejournal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/livejournal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/livejournal/ai-preferences/livejournal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/livejournal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/livejournal/data-license/livejournal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/livejournal-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://doc.livejournal.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: LiveJournal is a long‑standing blogging and social networking platform founded in 1999. It allows users to create journals, share posts, comment, and interact through communities. The service offers APIs for accessing public journal content, user profiles, and community feeds, supporting developers building integrations and analytics tools. LiveJournal continues to host a vibrant community of writers and readers worldwide.
image: https://l-stat.livejournal.net/img/og_image.jpg
layout: provider
modified: '2026-10-28'
name: LiveJournal
nav: Providers
network: true
overview: 'LiveJournal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blogging, Social, and Community.


  LiveJournal''s developer surface includes engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LiveJournal Domain Security
  slug: livejournal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: livejournal
tags:
- Company
- Blogging
- Social
- Community
website: https://www.livejournal.com/
---
