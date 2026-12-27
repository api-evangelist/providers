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
- description: Javascript event keycode list API
  name: Keycode Tool API
  slug: keycode-tool-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/remotebase/hosts/remotebase-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remotebase-hosts.yml
- group: other
  href: https://artifacts.apis.io/remotebase/vendors/remotebase-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remotebase-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remotebase.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://remotebase.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://remotebase.com/developers/keycode
- group: company
  title: ''
  type: Blog
  url: https://remotebase.com/blog
- group: auth
  href: https://artifacts.apis.io/remotebase/security/remotebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remotebase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remotebase.com
coverage:
  checked: '2026-12-20'
  detail: Developer portal page renders via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://remotebase.com/developers/keycode
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Remotebase provides forward-deployed engineers to integrate AI features, automate workflows, and accelerate product development for enterprises. Their platform matches vetted engineers with client projects, offering month‑to‑month engagements and handling tasks like invoice automation, data processing, and custom tool integration.
image: https://www.remotebase.com/images/socialcover.jpg
layout: provider
modified: '2026-12-20'
name: Remotebase
nav: Providers
network: true
overview: 'Remotebase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Artificial Intelligence, Automation, and Platform.


  Remotebase''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remotebase Domain Security
  slug: remotebase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remotebase
tags:
- Company
- Engineering
- Artificial Intelligence
- Automation
- Platform
website: https://remotebase.com
---
