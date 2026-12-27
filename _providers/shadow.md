---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
- description: Shadow GPU is Shadow's sovereign GPU cloud, delivered as a curated OpenStack 2024.1 deployment rather than a bespoke REST API. Every programmatic action — launching NVIDIA RTX 2000 Ada or RTX A4500 GP
  name: Shadow GPU (OpenStack API)
  slug: shadow-gpu-openstack
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/shadow/security/shadow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shadow.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://gpu-instances.shadow.tech/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://gpu-instances.shadow.tech/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://support.shadow.tech/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://shadow.tech/us/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gpu-instances.shadow.tech/en/#pricing
- group: start
  title: ''
  type: Login
  url: https://pc.shadow.tech/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shadow.tech/us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shadow.tech/us/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shadow.tech/
- group: design
  href: https://artifacts.apis.io/shadow/lifecycle/shadow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shadow-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/shadow/authentication/shadow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shadow-authentication.yml
- group: design
  href: https://artifacts.apis.io/shadow/conventions/shadow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shadow-conventions.yml
- group: design
  href: https://artifacts.apis.io/shadow/conformance/shadow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shadow-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/shadow/plans/shadow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shadow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shadow/rate-limits/shadow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shadow-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/shadow/packages/shadow-packages.yml
  title: ''
  type: Packages
  url: packages/shadow-packages.yml
- group: agent
  href: https://artifacts.apis.io/shadow/llms/shadow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shadow-llms.txt
- group: other
  href: https://artifacts.apis.io/shadow/privacy/shadow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shadow-privacy-policy.yml
created: '2026-08-17'
description: 'Shadow is a French cloud computing company founded in 2015, launched commercially in 2016, and chaired by OVHcloud founder Octave Klaba. It streams complete high-end Windows desktops (Shadow PC, Shadow PC Pro), sells Nextcloud-based storage as Shadow Drive, and sells sovereign GPU compute as Shadow GPU — an OpenStack 2024.1 platform running across seven regions in France, Germany, the United States and Canada. Shadow GPU is programmable only through the standard OpenStack API: a Keystone v3.14 identity endpoint answers anonymously at https://auth.<region>.os.shadow.tech/v3, fronting Nova (compute), Neutron and Octavia (networking / load balancing), Designate (DNS), Cinder and Glance (storage and images), Placement, Barbican (secrets), CloudKitty (rating) and the Skyline / Horizon dashboards, driven with the upstream openstack CLI, Terraform, Ansible, Pulumi or Cluster API. Shadow publishes no OpenAPI, AsyncAPI, first-party SDK, MCP server or A2A agent card of its own.'
image: https://gpu-instances.shadow.tech/assets/images/vignette.png
layout: provider
modified: '2026-08-17'
name: Shadow
nav: Providers
network: true
overview: 'Shadow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Computing, GPU, Cloud Gaming, and Infrastructure.


  Shadow''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, authentication, and 14 more developer resources.'
plans:
- name: Shadow Plans Pricing
  plan_count: 3
  slug: shadow-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Shadow Rate Limits
  slug: shadow-rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 29.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shadow/shadow-2026-09-02T155058.png
security:
- kind: authentication
  name: Shadow Authentication
  slug: shadow-authentication
  summary_line: keystone-password/keystone-application-credential · 2 schemes
- kind: domain-security
  name: Shadow Domain Security
  slug: shadow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shadow
tags:
- Company
- Cloud Computing
- GPU
- Cloud Gaming
- Infrastructure
- OpenStack
- AI Infrastructure
- Compute
- Storage
- Europe
website: https://shadow.tech/
---
