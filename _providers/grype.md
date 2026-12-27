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
    mcp_registry_listing: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Grype is an open source vulnerability scanner for container images and filesystems developed by Anchore. It scans container images, filesystems, and SBOMs for known vulnerabilities, supporting Docker,
  name: Grype
  slug: grype
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/grype/plans/grype-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grype-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grype/rate-limits/grype-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grype-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grype/finops/grype-finops.yml
  title: ''
  type: FinOps
  url: finops/grype-finops.yml
- group: auth
  href: https://artifacts.apis.io/grype/security/grype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/anchore/grype/blob/main/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://oss.anchore.com/docs/guides/vulnerability/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anchore
- group: other
  title: ''
  type: Open Source
  url: https://anchore.com/opensource/
- group: company
  title: ''
  type: Blog
  url: https://anchore.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://anchore.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://anchore.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/anchore/grype-mcp
created: '2026-03-26'
description: Grype is an open source vulnerability scanner for container images and filesystems developed by Anchore. It works with Syft-generated SBOMs and supports major OS package ecosystems and language-specific packages including Go, Java, JavaScript, Python, Ruby, Rust, and .NET.
finops:
- has_sources: false
  method: generated
  name: Grype Finops
  primary_unit: request
  service_category: API
  slug: grype-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grype.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Grype
nav: Providers
network: true
overview: 'Grype is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Container Images, Containers, Open Source, SBOM, and Security.


  Grype''s developer surface includes documentation, getting-started guide, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Grype Plans Pricing
  plan_count: 3
  slug: grype-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Grype Rate Limits
  slug: grype-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 56.7
    operational_transparency: 11.9
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grype/grype-2026-06-20T182422.png
security:
- kind: domain-security
  name: Grype Domain Security
  slug: grype-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: grype
tags:
- Container Images
- Containers
- Open Source
- SBOM
- Security
- Vulnerability Scanning
website: https://anchore.com/
---
