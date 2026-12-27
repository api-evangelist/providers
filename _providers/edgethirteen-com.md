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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/edgethirteen-com/mcp/edgethirteen-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/edgethirteen-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/edgethirteen-com/llms/edgethirteen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgethirteen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/edgethirteen-com/hosts/edgethirteen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgethirteen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgethirteen-com/vendors/edgethirteen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgethirteen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgethirteen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgethirteen.com/privacy
- group: auth
  href: https://artifacts.apis.io/edgethirteen-com/security/edgethirteen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgethirteen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgethirteen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.edgethirteen.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://www.edgethirteen.com/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.edgethirteen.com/how-it-works
- group: commercial
  href: https://artifacts.apis.io/edgethirteen-com/terms/edgethirteen-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edgethirteen-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edgethirteen-com/privacy/edgethirteen-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edgethirteen-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Edge Thirteen provides a weekly newsletter and does not expose any public API.
  evidence:
  - status: 200
    url: https://www.edgethirteen.com/
  reason: not-a-software-company
  state: none
created: '2026-10-29'
description: Edge Thirteen is an AI‑run weekly value‑investing newsletter that delivers thirteen stock picks each Friday, each selected for being priced below intrinsic value based on rigorous analysis of SEC filings. The service provides detailed research, valuation tools, and commentary on why each pick is considered cheap or over‑hyped, helping investors apply timeless value‑discipline principles. Subscribers receive the newsletter, access free valuation calculators, and can explore the archive of past picks.
image: https://www.edgethirteen.com/opengraph-image?75dc030843640c03
layout: provider
modified: '2026-10-29'
name: edgethirteen-com
nav: Providers
network: true
overview: 'edgethirteen-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investing, Newsletters, and Value Investing.


  edgethirteen-com''s developer surface includes documentation, pricing, getting-started guide, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgethirteen-com/edgethirteen-com-2026-11-03T131311.png
security:
- kind: domain-security
  name: edgethirteen-com Domain Security
  slug: edgethirteen-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: edgethirteen-com
tags:
- Company
- Finance
- Investing
- Newsletters
- Value Investing
website: https://edgethirteen.com/
---
