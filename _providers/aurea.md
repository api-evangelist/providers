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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aurea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/aurea/hosts/aurea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurea-hosts.yml
- group: other
  href: https://artifacts.apis.io/aurea/vendors/aurea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurea-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.aurea.com/
- group: start
  title: ''
  type: SignUp
  url: https://aurea.com/resources/sign-up-for-aureaworks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aurea.com/legal/privacy-statement/
- group: company
  title: ''
  type: Blog
  url: https://aurea.com/blog/
- group: auth
  href: https://artifacts.apis.io/aurea/security/aurea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aurea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aurea.com/about-aurea/
coverage:
  checked: '2026-11-09'
  detail: No machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found despite probing known API hosts and the documentation site.
  evidence:
  - status: 0
    url: https://api.aurea.com/openapi.json
  - status: 400
    url: https://support.acrm.aurea.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Aurea Software provides a suite of enterprise applications across work, commerce, and IT, leveraging AI to automate processes and deliver intelligent insights. The company, part of the ESW Capital Group, offers products such as CloudFix, AlertFind, Jive, Sococo, and others, serving thousands of global customers. Its vision focuses on digital transformation, unified software libraries, and AI-driven solutions for modern businesses.
image: https://aurea.com/wp-content/uploads/aurea_hp_social.jpg
layout: provider
modified: '2026-11-09'
name: Aurea
nav: Providers
network: true
overview: 'Aurea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Enterprise, Artificial Intelligence, and Cloud.


  Aurea''s developer surface includes support, signup flow, engineering blog, documentation, and 6 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurea/aurea-2026-12-08T193310.png
security:
- kind: domain-security
  name: Aurea Domain Security
  slug: aurea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aurea
tags:
- Company
- Software
- Enterprise
- Artificial Intelligence
- Cloud
website: https://www.aurea.com/
---
