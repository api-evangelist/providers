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
  href: https://artifacts.apis.io/uptima/hosts/uptima-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uptima-hosts.yml
- group: build
  href: https://artifacts.apis.io/uptima/integrations/uptima-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uptima-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uptima/vendors/uptima-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uptima-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uptima/security/uptima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptima-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uptima.com/
- group: company
  title: ''
  type: About
  url: https://www.uptima.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.uptima.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.uptima.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uptima.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.uptima.com/about-us/careers
- group: other
  title: ''
  type: CaseStudies
  url: https://www.uptima.com/case-studies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uptima/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/uptimaofficial
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@uptima
coverage:
  checked: '2026-12-24'
  detail: Uptima is a Salesforce and AI consulting partner whose site (www.uptima.com, including its Visual Context Engine product page) mentions no API, developer docs, SDK or webhooks; it publishes no llms.txt or sitemap, and no docs/developer/api subdomain resolves.
  evidence:
  - status: 200
    url: https://www.uptima.com/
  - status: 200
    url: https://www.uptima.com/visual-context-engine
  - status: 404
    url: https://www.uptima.com/llms.txt
  - status: 404
    url: https://www.uptima.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Uptima provides Salesforce and AI‑enabled software solutions and managed services to companies in manufacturing, construction, medical technology, and home‑and‑trade services. It embeds AI into service‑to‑revenue workflows and offers advisory, implementation, and ongoing optimization to streamline sales, service, field operations, contracts, billing, and asset management.
image: https://cdn.prod.website-files.com/67d18d987a52ccd810a5b040/67e0c95a4227982a512a7944_Uptima-Logo-White-Color-Icon.svg
layout: provider
modified: '2026-12-24'
name: Uptima
nav: Providers
network: true
overview: 'Uptima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Salesforce, Artificial Intelligence, Consulting, and Field Service Management.


  Uptima''s developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
  name: Uptima Domain Security
  slug: uptima-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uptima
tags:
- Company
- Salesforce
- Artificial Intelligence
- Consulting
- Field Service Management
- Manufacturing
- Agentforce
website: https://www.uptima.com/
---
