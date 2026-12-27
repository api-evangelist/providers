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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The official public API for the Manifest Cyber platform v1. Used by Manifest''s frontend apps and internal ETL processes to access SBOM data, vulnerability analysis, and software supply chain security '
  name: Manifest Cyber API
  slug: manifest-cyber-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: Asset and component inventory
  name: Manifest Cyber Assets API
  slug: manifest-cyber-assets-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: Organization management
  name: Manifest Cyber Organizations API
  slug: manifest-cyber-organizations-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: Product hierarchy and metadata
  name: Manifest Cyber Products API
  slug: manifest-cyber-products-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: Software Bill of Materials uploads and management
  name: Manifest Cyber SBO Ms API
  slug: manifest-cyber-sboms-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: User management
  name: Manifest Cyber Users API
  slug: manifest-cyber-users-api
- baseURL: https://app.manifestcyber.com/api/v1
  baseurl_source: declared
  description: Vulnerability triage and custom vulnerability ingestion
  name: Manifest Cyber Vulnerabilities API
  slug: manifest-cyber-vulnerabilities-api
artifact_total: 20
collections:
- collection_type: open
  name: Manifest Cyber Assets API
  slug: open-manifest-cyber-assets-api
- collection_type: open
  name: Manifest Cyber Organizations API
  slug: open-manifest-cyber-organizations-api
- collection_type: open
  name: Manifest Cyber Products API
  slug: open-manifest-cyber-products-api
- collection_type: open
  name: Manifest Cyber SBO Ms API
  slug: open-manifest-cyber-sboms-api
- collection_type: open
  name: Manifest Cyber Users API
  slug: open-manifest-cyber-users-api
- collection_type: open
  name: Manifest Cyber Vulnerabilities API
  slug: open-manifest-cyber-vulnerabilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/manifest-cyber/plans/manifest-cyber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manifest-cyber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/manifest-cyber/rate-limits/manifest-cyber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manifest-cyber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manifest-cyber/finops/manifest-cyber-finops.yml
  title: ''
  type: FinOps
  url: finops/manifest-cyber-finops.yml
- group: other
  href: https://artifacts.apis.io/manifest-cyber/capabilities/manifest-cyber-capability-edges.yml
  title: Manifest Cyber Business Capability Map
  type: CapabilityMap
  url: capabilities/manifest-cyber-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/manifest-cyber/security/manifest-cyber-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/manifest-cyber-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/manifest-cyber/security/manifest-cyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifest-cyber-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manifest-cyber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manifestcyber
- group: company
  title: ''
  type: Website
  url: https://manifestcyber.com/
- group: company
  title: ''
  type: Blog
  url: https://manifestcyber.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/manifest-cyber/compliance/manifest-cyber-compliance.yml
  title: ''
  type: Attestations
  url: compliance/manifest-cyber-compliance.yml
created: '2025-02-12'
description: Manifest Cyber provides a cybersecurity platform with an official public API for accessing software bill of materials (SBOM) data, vulnerability analysis, and supply chain security information used by Manifest's frontend apps and internal ETL pipelines.
finops:
- has_sources: false
  method: generated
  name: Manifest Cyber Finops
  primary_unit: request
  service_category: API
  slug: manifest-cyber-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manifest-cyber.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.manifestcyber.com over HTTP.
  name: Manifest Cyber MCP Server
  slug: manifest-cyber
modified: '2026-04-28'
name: Manifest Cyber
nav: Providers
network: true
overview: 'Manifest Cyber publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assets API, Organizations API, Products API, and 4 more. Tagged areas include Cybersecurity, SBOM, Supply Chain Security, and Vulnerability Management.


  The Manifest Cyber catalog on APIs.io includes 1 Spectral governance ruleset.


  Manifest Cyber''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Manifest Cyber Plans Pricing
  plan_count: 3
  slug: manifest-cyber-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Manifest Cyber Rate Limits
  slug: manifest-cyber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Manifest Cyber API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: manifest-cyber-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 27.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 11.6
    discoverability: 60.0
    operational_transparency: 11.9
  previous_composite: 28.0
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/manifest-cyber/manifest-cyber-2026-06-20T184923.png
security:
- kind: domain-security
  name: Manifest Cyber Domain Security
  slug: manifest-cyber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Manifest Cyber Trust Center
  slug: manifest-cyber-trust-center
  summary_line: ISO 27001, FedRAMP, GDPR
slug: manifest-cyber
tags:
- Cybersecurity
- SBOM
- Supply Chain Security
- Vulnerability Management
website: https://manifestcyber.com/
---
