---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EchelonGraph Agentic Access
  operation_count: 48
  slug: echelongraph-io-agentic-access
  summary_line: 48 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.echelongraph.io/api/v1/public
  baseurl_source: declared
  description: EchelonGraph's public CVE API is free and keyless. It returns CVE records with NVD, CISA KEV and EPSS data and the advisories of national security authorities, each credited to its source. It also mat
  name: EchelonGraph public CVE API
  slug: echelongraph-io-api
- description: EchelonGraph's MCP server, echelongraph-mcp, gives AI agents the same keyless CVE, KEV, EPSS, CWE, vendor-advisory and exposure data as the public CVE API. It is hosted at mcp.echelongraph.io and also
  name: EchelonGraph MCP server
  slug: echelongraph-io-mcp
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/echelongraph-io/rate-limits/echelongraph-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/echelongraph-io-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/echelongraph-io/mcp/echelongraph-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/echelongraph-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/echelongraph-io/agentic-access/echelongraph-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/echelongraph-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/echelongraph-io/finops/echelongraph-io-finops.yml
  title: ''
  type: FinOps
  url: finops/echelongraph-io-finops.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/errors/echelongraph-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/echelongraph-io-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/well-known/echelongraph-io-mta-sts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echelongraph-io-mta-sts-security.txt
- group: build
  href: https://artifacts.apis.io/echelongraph-io/integrations/echelongraph-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/echelongraph-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/echelongraph-io/capabilities/echelongraph-io-capability-edges.yml
  title: EchelonGraph Business Capability Map
  type: CapabilityMap
  url: capabilities/echelongraph-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/echelongraph-io/plans/echelongraph-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echelongraph-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/rules/echelongraph-io-rules.yml
  title: ''
  type: Spectral
  url: rules/echelongraph-io-rules.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/json-ld/echelongraph-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/echelongraph-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/echelongraph-io/vocabulary/echelongraph-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/echelongraph-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/data-model/echelongraph-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echelongraph-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/echelongraph-io/changelog/echelongraph-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/echelongraph-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/conventions/echelongraph-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echelongraph-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://echelongraph.io/security
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/authentication/echelongraph-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echelongraph-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/echelongraph-io/conformance/echelongraph-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echelongraph-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/echelongraph-io/llms/echelongraph-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echelongraph-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/well-known/echelongraph-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echelongraph-io-security.txt
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/well-known/echelongraph-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echelongraph-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/echelongraph-io/well-known/echelongraph-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echelongraph-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/echelongraph-io/hosts/echelongraph-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echelongraph-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/echelongraph-io/vendors/echelongraph-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echelongraph-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/echelongraph-io/packages/echelongraph-io-packages.yml
  title: ''
  type: SDKs
  url: packages/echelongraph-io-packages.yml
- group: build
  href: https://artifacts.apis.io/echelongraph-io/packages/echelongraph-io-packages.yml
  title: ''
  type: Packages
  url: packages/echelongraph-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echelongraph.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.echelongraph.io/
- group: auth
  title: ''
  type: Security
  url: https://echelongraph.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echelongraph.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/echelongraph
- group: operate
  title: ''
  type: ChangeLog
  url: https://echelongraph.io/changelog
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/security/echelongraph-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/echelongraph-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/security/echelongraph-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echelongraph-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echelongraph-io/security/echelongraph-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echelongraph-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echelongraph.io/
- group: docs
  title: ''
  type: Documentation
  url: https://echelongraph.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://echelongraph.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://echelongraph.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://echelongraph.io/blog
- group: other
  title: ''
  type: APICatalog
  url: https://echelongraph.io/.well-known/api-catalog
created: '2026-11-06'
description: EchelonGraph's public CVE API is free and keyless. It returns CVE records with NVD, CISA KEV and EPSS data and the advisories of national security authorities, each credited to its source. EchelonGraph, a cloud security and compliance company, publishes it alongside a hosted MCP server, echelongraph-mcp, that exposes the same data to AI agents.
finops:
- has_sources: true
  method: derived
  name: EchelonGraph Finops
  primary_unit: ''
  service_category: ''
  slug: echelongraph-io-finops
  template: true
image: https://echelongraph.io/og-image.png
json_schemas:
- name: CVE
  property_count: 94
  slug: echelongraph-io-cve
- name: GetApiV1PublicCvesIdRelatedResponse
  property_count: 4
  slug: echelongraph-io-get-api-v1-public-cves-id-related-response
- name: GetApiV1PublicCvesResponse
  property_count: 5
  slug: echelongraph-io-get-api-v1-public-cves-response
- name: GetApiV1PublicVendorAdvisoriesVendorAdvisoryidResponse
  property_count: 7
  slug: echelongraph-io-get-api-v1-public-vendor-advisories-vendor-advisoryid-response
- name: GetCveEnrichmentResponse
  property_count: 23
  slug: echelongraph-io-get-cve-enrichment-response
- name: GetCveRemediationResponse
  property_count: 16
  slug: echelongraph-io-get-cve-remediation-response
- name: GetVendorAdvisoryResponse
  property_count: 33
  slug: echelongraph-io-get-vendor-advisory-response
- name: MatchCvesBatchResponse
  property_count: 5
  slug: echelongraph-io-match-cves-batch-response
- name: MatchCvesResponse
  property_count: 26
  slug: echelongraph-io-match-cves-response
- name: PostApiV1PublicCvesMatchBatchResponse
  property_count: 7
  slug: echelongraph-io-post-api-v1-public-cves-match-batch-response
- name: PostApiV1ScanIacResponse
  property_count: 2
  slug: echelongraph-io-post-api-v1-scan-iac-response
- name: PostSkserverProvidersRequest
  property_count: 5
  slug: echelongraph-io-post-skserver-providers-request
jsonld:
- class_count: 47
  name: Echelongraph Io Context
  property_count: 356
  slug: echelongraph-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.echelongraph.io; 16 tools listed.
  name: EchelonGraph MCP server (echelongraph-mcp)
  slug: echelongraph-mcp-server-echelongraph-mcp
modified: '2026-12-07'
name: EchelonGraph
nav: Providers
network: true
overview: 'EchelonGraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including public CVE API, and 1 more. Tagged areas include Company, Artificial Intelligence, Cloud, Security, and Compliance.


  The EchelonGraph catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EchelonGraph''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: EchelonGraph Plans Pricing
  plan_count: 2
  slug: echelongraph-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: EchelonGraph Rate Limits
  slug: echelongraph-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: EchelonGraph API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 6
  slug: echelongraph-io-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.2
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EchelonGraph Authentication
  slug: echelongraph-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EchelonGraph Domain Security
  slug: echelongraph-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EchelonGraph Vulnerability Disclosure
  slug: echelongraph-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EchelonGraph Trust Center
  slug: echelongraph-io-trust-center
  summary_line: ISO 27001, GDPR
slug: echelongraph-io
tags:
- Company
- Artificial Intelligence
- Cloud
- Security
- Compliance
- Monitoring
website: https://echelongraph.io/
---
