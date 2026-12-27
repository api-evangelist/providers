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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Uneed Agentic Access
  operation_count: 2
  slug: uneed-best-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://mcp.uneed.best
  baseurl_source: declared
  description: The Products API from Uneed, for products.
  name: Uneed Products API
  slug: uneed-best-products-api
- baseURL: https://mcp.uneed.best
  baseurl_source: declared
  description: The Search API from Uneed, for search.
  name: Uneed Search API
  slug: uneed-best-search-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/uneed-best/agentic-access/uneed-best-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uneed-best-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/uneed-best/plans/uneed-best-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uneed-best-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uneed-best/rules/uneed-best-rules.yml
  title: ''
  type: Spectral
  url: rules/uneed-best-rules.yml
- group: design
  href: https://artifacts.apis.io/uneed-best/errors/uneed-best-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uneed-best-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uneed-best/conformance/uneed-best-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uneed-best-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uneed-best/llms/uneed-best-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uneed-best-llms.txt
- group: other
  href: https://artifacts.apis.io/uneed-best/hosts/uneed-best-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uneed-best-hosts.yml
- group: other
  href: https://artifacts.apis.io/uneed-best/vendors/uneed-best-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uneed-best-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.uneed.best/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.uneed.best/llms.txt
- group: auth
  href: https://artifacts.apis.io/uneed-best/security/uneed-best-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uneed-best-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uneed.best/
- group: docs
  title: ''
  type: Documentation
  url: https://www.uneed.best/tool/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.uneed.best/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uneed.best/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.uneed.best/blog
- group: operate
  title: ''
  type: Support
  url: https://help.uneed.best/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uneed.best/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uneed.best/privacy-policy
created: '2026-11-27'
description: Uneed is a social launchpad for tech products that helps makers get guaranteed homepage visibility, powerful SEO backlinks, and community feedback. It showcases daily product launches, offers pricing plans, and provides tools for creators to submit and promote their products. The platform includes a blog, pricing page, support resources, and a Pro membership with additional features.
image: https://www.uneed.best/_og/d/c_Default.png
layout: provider
modified: '2026-11-27'
name: Uneed
nav: Providers
network: true
overview: 'Uneed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Products API and Search API. Tagged areas include Launchpad, Community, SEO, and Tech Tools.


  The Uneed catalog on APIs.io includes 1 Spectral governance ruleset.


  Uneed''s developer surface includes changelog, API reference, documentation, getting-started guide, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Uneed Plans Pricing
  plan_count: 10
  slug: uneed-best-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Uneed API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: uneed-best-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 39.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Uneed Domain Security
  slug: uneed-best-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uneed-best
tags:
- Launchpad
- Community
- SEO
- Tech Tools
website: https://uneed.best/
---
