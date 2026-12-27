---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Account API from PlyMove — 1 operation(s) for account.
  name: PlyMove Account API
  slug: plymove-com-account-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Analyses API from PlyMove — 7 operation(s) for analyses.
  name: PlyMove Analyses API
  slug: plymove-com-analyses-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Auth API from PlyMove — 1 operation(s) for auth.
  name: PlyMove Auth API
  slug: plymove-com-auth-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Billing API from PlyMove — 5 operation(s) for billing.
  name: PlyMove Billing API
  slug: plymove-com-billing-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Capabilities API from PlyMove — 1 operation(s) for capabilities.
  name: PlyMove Capabilities API
  slug: plymove-com-capabilities-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Health API from PlyMove — 1 operation(s) for health.
  name: PlyMove Health API
  slug: plymove-com-health-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Internal API from PlyMove — 1 operation(s) for internal.
  name: PlyMove Internal API
  slug: plymove-com-internal-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Jobs API from PlyMove — 1 operation(s) for jobs.
  name: PlyMove Jobs API
  slug: plymove-com-jobs-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Ready API from PlyMove — 1 operation(s) for ready.
  name: PlyMove Ready API
  slug: plymove-com-ready-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Storyboard API from PlyMove — 3 operation(s) for storyboard.
  name: PlyMove Storyboard API
  slug: plymove-com-storyboard-api
- baseURL: https://api.plymove.com
  baseurl_source: declared
  description: The Webhooks API from PlyMove — 1 operation(s) for webhooks.
  name: PlyMove Webhooks API
  slug: plymove-com-webhooks-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/plymove-com/plans/plymove-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plymove-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plymove-com/data-model/plymove-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plymove-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/plymove-com/errors/plymove-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plymove-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/plymove-com/mcp/plymove-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plymove-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/plymove-com/hosts/plymove-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plymove-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plymove-com/vendors/plymove-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plymove-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plymove-com/security/plymove-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plymove-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plymove.com/
- group: docs
  title: ''
  type: Documentation
  url: https://plymove.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plymove.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://plymove.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plymove.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plymove.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://plymove.com/status
created: '2026-11-21'
description: PlyMove provides an AI‑enhanced chess teaching service that generates pedagogical storyboards, lesson chapters, and move explanations tailored to a learner’s Elo rating. By combining Stockfish engine analysis with learned annotation priors, PlyMove offers REST and MCP endpoints for position analysis, game annotation, comparative move evaluation, and what‑if scenario generation. The platform is aimed at developers integrating adaptive chess education into apps, offering prepaid API credits and custom pricing for high‑volume use.
image: https://plymove.com/og.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plymove.com.
  name: PlyMove MCP Server
  slug: plymove-com-mcp-yml
modified: '2026-11-21'
name: PlyMove
nav: Providers
network: true
overview: 'PlyMove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Analyses API, Auth API, and 8 more. Tagged areas include Artificial Intelligence, Chess, Education, and Developers.


  PlyMove''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: PlyMove Plans Pricing
  plan_count: 2
  slug: plymove-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 38.1
    developer_ergonomics: 18.6
    discoverability: 60.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PlyMove Domain Security
  slug: plymove-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: plymove-com
tags:
- Artificial Intelligence
- Chess
- Education
- Developers
website: https://plymove.com/
---
