---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cerebrum MCP provides tool definitions for search_literature and get_trending via JSON-RPC.
  name: Cerebrum MCP
  slug: cerebrum-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/askcerebrum-org/plans/askcerebrum-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askcerebrum-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/askcerebrum-org/llms/askcerebrum-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askcerebrum-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/askcerebrum-org/mcp/askcerebrum-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askcerebrum-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/askcerebrum-org/hosts/askcerebrum-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askcerebrum-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/askcerebrum-org/vendors/askcerebrum-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askcerebrum-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/askcerebrum-org/security/askcerebrum-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askcerebrum-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askcerebrum.org/
- group: docs
  title: ''
  type: Documentation
  url: https://askcerebrum.org/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://askcerebrum.org/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askcerebrum.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askcerebrum.org/privacy
- group: operate
  title: ''
  type: Contact
  url: https://askcerebrum.org/contact
- group: commercial
  href: https://artifacts.apis.io/askcerebrum-org/terms/askcerebrum-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askcerebrum-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askcerebrum-org/privacy/askcerebrum-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askcerebrum-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askcerebrum-org/eligibility/askcerebrum-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askcerebrum-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askcerebrum-org/ai-preferences/askcerebrum-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askcerebrum-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askcerebrum-org/data-license/askcerebrum-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askcerebrum-org-data-license.yml
created: '2026-11-01'
description: Cerebrum is a free scientific literature search tool that uses AI to answer questions by querying open scholarly databases such as Europe PMC, PubMed, OpenAlex, and Semantic Scholar. It provides citations with DOIs, offers a learning companion called Nova, and operates without ads or tracking. The service is free with usage limits, and a paid tier removes caps. The platform is independent, built by its founder Dusty, and emphasizes transparency and privacy.
image: https://askcerebrum.org/og-image.png?v=20261015b
layout: provider
mcp_servers:
- description: Remote MCP server at askcerebrum.org.
  name: Cerebrum MCP Server
  slug: askcerebrum-org-mcp-yml
modified: '2026-11-01'
name: Cerebrum
nav: Providers
network: true
overview: 'Cerebrum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Scientific, Search, Open Data, and Education.


  Cerebrum''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: Cerebrum Plans Pricing
  plan_count: 6
  slug: askcerebrum-org-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askcerebrum-org/askcerebrum-org-2026-12-08T192952.png
security:
- kind: domain-security
  name: Cerebrum Domain Security
  slug: askcerebrum-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: askcerebrum-org
tags:
- Artificial Intelligence
- Scientific
- Search
- Open Data
- Education
- Company
website: https://askcerebrum.org/
---
