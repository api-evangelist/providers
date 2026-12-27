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
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via the Help Center but no machine-readable contract was found.
  name: Bloomfire API
  slug: bloomfire-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bloomfire/well-known/bloomfire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomfire-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomfire/hosts/bloomfire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomfire-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomfire/vendors/bloomfire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomfire-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomfire.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.bloomfire.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomfire.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://bloomfire.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bloomfire.com/posts/3492780-getting-started-with-bloomfire
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomfire
- group: auth
  href: https://artifacts.apis.io/bloomfire/security/bloomfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomfire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloomfire.com
- group: commercial
  title: ''
  type: Pricing
  url: https://bloomfire.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://bloomfire.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://bloomfire.com/resources/
- group: commercial
  href: https://artifacts.apis.io/bloomfire/terms/bloomfire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomfire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomfire/privacy/bloomfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomfire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomfire/eligibility/bloomfire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomfire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomfire/ai-preferences/bloomfire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomfire-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: Help Center pages are rendered via JavaScript, preventing extraction of a machine-readable spec.
  evidence:
  - status: 200
    url: https://help.bloomfire.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Bloomfire provides an AI‑first, headless platform for enterprise knowledge management. Their Governed Context for Enterprise AI unifies data, content, and AI models, offering modular services like Universal Connector Framework, Ontology Management, Content Guardrails, and AI‑driven search and summarization. The platform enables organizations to capture, curate, and retrieve enterprise context at scale, supporting use‑cases from conversational AI assistants to analytics and compliance. Bloomfire’s API‑first design lets developers integrate these capabilities into custom applications, driving intelligent insights across the enterprise.
layout: provider
modified: '2026-11-02'
name: Bloomfire
nav: Providers
network: true
overview: 'Bloomfire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Management, Enterprise, Platform, and API-First.


  Bloomfire''s developer surface includes support, getting-started guide, pricing, engineering blog, documentation, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bloomfire Domain Security
  slug: bloomfire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloomfire
tags:
- Artificial Intelligence
- Knowledge Management
- Enterprise
- Platform
- API-First
website: https://bloomfire.com
---
