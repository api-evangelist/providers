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
api_count: 1
apis:
- description: Help Center for Sorcero platform users
  name: Sorcero Help Center
  slug: sorcero-help-center
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sorcero/llms/sorcero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sorcero-llms.txt
- group: other
  href: https://artifacts.apis.io/sorcero/hosts/sorcero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sorcero-hosts.yml
- group: other
  href: https://artifacts.apis.io/sorcero/vendors/sorcero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sorcero-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sorcero.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sorcero.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.sorcero.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sorcero.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sorcero.com/company/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sorcero.com/releases
- group: company
  title: ''
  type: Blog
  url: https://www.sorcero.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sorcero.com/en/article/getting-started-preparing-for-a-stakeholder-call
- group: docs
  title: ''
  type: Documentation
  url: https://help.sorcero.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sorcero
- group: auth
  href: https://artifacts.apis.io/sorcero/security/sorcero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorcero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sorcero.com
coverage:
  checked: '2026-12-22'
  detail: Help Center provides HTML docs but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.sorcero.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sorcero provides an AI‑driven data intelligence platform for life‑sciences organizations, enabling medical affairs, scientific communications, safety insights, and literature monitoring. Their solutions help pharmaceutical and biotech companies accelerate research, streamline field medical insights, and generate plain‑language summaries, leveraging large‑language‑model technology to transform complex scientific content into actionable intelligence.
layout: provider
modified: '2026-12-22'
name: Sorcero
nav: Providers
network: true
overview: 'Sorcero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Life Sciences, Medical Affairs, Scientific Communications, and Data Intelligence.


  Sorcero''s developer surface includes support, changelog, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sorcero Domain Security
  slug: sorcero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sorcero
tags:
- Artificial Intelligence
- Life Sciences
- Medical Affairs
- Scientific Communications
- Data Intelligence
website: https://www.sorcero.com
---
