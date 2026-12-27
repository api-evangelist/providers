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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/logik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.logikcull.com/company/security
- group: agent
  href: https://artifacts.apis.io/logik/llms/logik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logik-llms.txt
- group: agent
  href: https://artifacts.apis.io/logik/well-known/logik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logik-well-known.yml
- group: other
  href: https://artifacts.apis.io/logik/hosts/logik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logik-hosts.yml
- group: other
  href: https://artifacts.apis.io/logik/vendors/logik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logik-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.logikcull.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logikcull.com/
- group: auth
  title: ''
  type: Security
  url: https://www.logikcull.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logikcull.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.logikcull.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.logikcull.com/blog-categories/news
- group: company
  title: ''
  type: Blog
  url: https://www.logikcull.com/learning/blog
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.logikcull.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logikcull
- group: auth
  href: https://artifacts.apis.io/logik/security/logik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logik/security/logik-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logik-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logik/security/logik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.logikcull.com/
coverage:
  checked: '2026-12-06'
  detail: Documentation is served as JavaScript‑rendered pages preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.logikcull.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Logik provides an AI‑powered eDiscovery platform that automates the entire legal discovery workflow, from data collection and processing to review, analysis, and production. The service supports generative AI features, integrates with numerous data sources, and offers secure legal hold, case management, and public‑records handling for corporate, government, law‑firm, and educational customers. Logikcull aims to simplify complex litigation processes, reduce costs, and accelerate case outcomes through a cloud‑native, scalable solution.
image: https://cdn.prod.website-files.com/693fd6e79c9339357743b4aa/693ff13d837efad671da68f9_og-image.png
layout: provider
modified: '2026-12-06'
name: Logik
nav: Providers
network: true
overview: 'Logik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eDiscovery, Legal Tech, Artificial Intelligence, and Cloud.


  Logik''s developer surface includes pricing, engineering blog, documentation, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 20.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/logik/logik-2026-12-08T225210.png
security:
- kind: domain-security
  name: Logik Domain Security
  slug: logik-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Logik Vulnerability Disclosure
  slug: logik-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Logik Trust Center
  slug: logik-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: logik
tags:
- Company
- eDiscovery
- Legal Tech
- Artificial Intelligence
- Cloud
website: https://www.logikcull.com/
---
