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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/stimulsoft-com/vendors/stimulsoft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stimulsoft-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/stimulsoft-com/plans/stimulsoft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stimulsoft-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stimulsoft-com/conformance/stimulsoft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stimulsoft-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stimulsoft-com/llms/stimulsoft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stimulsoft-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stimulsoft-com/hosts/stimulsoft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stimulsoft-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stimulsoft.com/en/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.stimulsoft.com/en/support
- group: start
  title: ''
  type: SignUp
  url: https://www.stimulsoft.com/en/blog/articles/registering-a-license-key-in-stimulsoft-components
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stimulsoft
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.stimulsoft.com/en/licensing/developers
- group: company
  title: ''
  type: Blog
  url: https://www.stimulsoft.com/en/blog/articles
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stimulsoft.com/en/blog/articles/stimulsoft-documentation-mcp-server
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stimulsoft.com/
- group: auth
  href: https://artifacts.apis.io/stimulsoft-com/security/stimulsoft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stimulsoft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stimulsoft.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://www.stimulsoft.com/en/licensing/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stimulsoft provides a comprehensive suite of reporting and data analysis tools for developers across multiple platforms, including .NET, JavaScript, Blazor, PHP, Angular, and more. Their products enable creation of reports, dashboards, and forms with rich visualizations, supporting export to formats like PDF, Excel, HTML, and CSV. Stimulsoft serves a global customer base, offering cloud and on‑premise solutions, extensive documentation, and a free trial, positioning itself as a versatile reporting engine for enterprise and individual developers.
image: https://www.stimulsoft.com/favicon-256.png
layout: provider
modified: '2026-11-26'
name: Stimulsoft
nav: Providers
network: true
overview: 'Stimulsoft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Reporting, Dashboards, Designer, Cloud, and Servers.


  Stimulsoft''s developer surface includes support, signup flow, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: Stimulsoft Plans Pricing
  plan_count: 4
  slug: stimulsoft-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 24.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stimulsoft Domain Security
  slug: stimulsoft-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stimulsoft-com
tags:
- Reporting
- Dashboards
- Designer
- Cloud
- Servers
- Artificial Intelligence
- Developer Tools
website: https://stimulsoft.com/
---
