---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Drop-in OpenAI-compatible inference API on Flume Fabric''s bare-metal, single-tenant GPU cloud, optimized for high-throughput batch and conversational workloads (chat, document extraction, embeddings) '
  name: Flume Fabric Inference API
  slug: fabric-inference-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/flume/cli/flume-cli.yml
  title: ''
  type: CLI
  url: cli/flume-cli.yml
- group: design
  href: https://artifacts.apis.io/flume/conventions/flume-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flume-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flume/authentication/flume-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flume-authentication.yml
- group: design
  href: https://artifacts.apis.io/flume/lifecycle/flume-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flume-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flume/conformance/flume-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flume-conformance.yml
- group: other
  href: https://artifacts.apis.io/flume/a2a/flume-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flume-a2a.yml
- group: other
  href: https://artifacts.apis.io/flume/hosts/flume-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flume-hosts.yml
- group: build
  href: https://artifacts.apis.io/flume/integrations/flume-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flume-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flume/vendors/flume-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flume-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vanta.com/
- group: auth
  href: https://artifacts.apis.io/flume/security/flume-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flume-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flumefabric.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.flumefabric.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flumefabric.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flumefabric.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/flumefabric.com/trust/0qsnceoy25u0p85ew0wj
created: '2026-12-16'
description: Flume (Flume Internet, Inc.) builds Fabric, an inference delivery network that deploys GPU clusters into the stranded power, cooling and metro fiber capacity of Class A commercial buildings. For real estate partners it converts unused 480V capacity into metro-local AI inference sites without permitting; for developers it offers bare-metal, single-tenant GPU cloud with low-latency city-local inference and private DirectConnect interconnects to AWS, GCP, Azure, Oracle and customer VPCs.
image: https://cdn.prod.website-files.com/6a341c25a0aec1b51be601b0/6a3a12a890ee432f00cd6e6c_favicon_www_flumefabric_com_32x32.png
layout: provider
modified: '2026-12-16'
name: Flume
nav: Providers
network: true
overview: 'Flume is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inference, GPU Cloud, Bare Metal, and Edge Computing.


  Flume''s developer surface includes CLI, authentication, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Flume Plans Pricing
  plan_count: 0
  slug: flume-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Flume Rate Limits
  slug: flume-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 21.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flume Authentication
  slug: flume-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flume Domain Security
  slug: flume-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flume
tags:
- Company
- Inference
- GPU Cloud
- Bare Metal
- Edge Computing
- Infrastructure
- Real Estate
website: https://www.flumefabric.com/
---
