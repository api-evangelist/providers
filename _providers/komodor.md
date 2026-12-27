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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Komodor clusters, services, monitors, RBAC policies, and integrations programmatically. Authentication uses an API key generated from the API Keys tab in the User Settings page a
  name: Komodor REST API
  slug: rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/komodor/security/komodor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komodor-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/komodor-ltd
- group: company
  title: ''
  type: Website
  url: https://komodor.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.komodor.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/komodorio
- group: other
  title: ''
  type: Helm Charts
  url: https://github.com/komodorio/helm-charts
- group: commercial
  title: ''
  type: Pricing
  url: https://komodor.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.komodor.com/signup
- group: learn
  title: ''
  type: Learn
  url: https://komodor.com/learn/kubernetes-observability/
- group: agent
  title: ''
  type: LlmsText
  url: https://komodor.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://komodor.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/komodorio/terraform-provider-agentops
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/komodorio/hello-world-continual-learning
created: '2026-05-11'
description: Komodor is an autonomous AI SRE platform for Kubernetes observability, troubleshooting, and operations across multiple clusters. The platform surfaces cluster events, deployment timelines, dependency maps, and remediation runbooks to help platform and SRE teams diagnose incidents faster. Komodor exposes a REST API plus a Terraform provider for managing clusters, services, monitors, and policies, authenticated with API keys generated from the User Settings page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/komodor.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.komodor.com over HTTP.
  name: Komodor MCP Server
  slug: komodor
modified: '2026-05-11'
name: Komodor
nav: Providers
network: true
overview: 'Komodor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kubernetes, Observability, SRE, Troubleshooting, and DevOps.


  Komodor''s developer surface includes documentation, pricing, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/komodor/komodor-2026-06-20T184129.png
security:
- kind: domain-security
  name: Komodor Domain Security
  slug: komodor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: komodor
tags:
- Kubernetes
- Observability
- SRE
- Troubleshooting
- DevOps
- Cloud-Native
website: https://komodor.com
---
