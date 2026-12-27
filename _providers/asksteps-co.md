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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Asksteps provides an API for forms, funnels and PDF handling as described in the developer portal.
  name: Asksteps API
  slug: asksteps-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/asksteps-co/llms/asksteps-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asksteps-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/asksteps-co/mcp/asksteps-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asksteps-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asksteps-co/well-known/asksteps-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asksteps-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/asksteps-co/hosts/asksteps-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asksteps-co-hosts.yml
- group: auth
  href: https://artifacts.apis.io/asksteps-co/security/asksteps-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asksteps-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asksteps.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://asksteps.co/entwickler
- group: docs
  title: ''
  type: Documentation
  url: https://asksteps.co/entwickler/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://asksteps.co/entwickler/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://asksteps.co/online-funnels
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asksteps.co/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asksteps.co/datenschutz
- group: commercial
  href: https://artifacts.apis.io/asksteps-co/terms/asksteps-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asksteps-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asksteps-co/privacy/asksteps-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asksteps-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asksteps-co/eligibility/asksteps-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asksteps-co-eligibility.yml
created: '2026-11-01'
description: Asksteps provides online form, funnel, and PDF solutions for developers and agencies. Their platform enables creation of custom web forms, PDF conversion, and automated lead funnels, supporting multilingual interfaces and integration with MCP servers. The service offers design customization, pricing plans, and compliance documentation, targeting businesses seeking digital form automation and workflow optimization.
layout: provider
mcp_servers:
- description: Remote MCP server at api.asksteps.co.
  name: asksteps MCP Server
  slug: asksteps-co-mcp-yml
modified: '2026-11-01'
name: asksteps
nav: Providers
network: true
overview: 'asksteps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forms, PDFs, Funnels, and Automation.


  asksteps'' developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/asksteps-co/asksteps-co-2026-12-08T193010.png
security:
- kind: domain-security
  name: asksteps Domain Security
  slug: asksteps-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asksteps-co
tags:
- Company
- Forms
- PDFs
- Funnels
- Automation
- Developer Tools
website: https://asksteps.co/
---
