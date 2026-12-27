---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{FortiSIEM_Supervisor_IP}/phoenix/rest
  baseurl_source: declared
  description: 'The FortiSIEM REST API is the integration interface of Fortinet''s security information and event management platform, served from each customer''s own FortiSIEM Supervisor. It lets security operations '
  name: FortiSIEM REST API
  slug: fortisiem-rest-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/fortinet/capabilities/fortinet-capability-edges.yml
  title: Fortinet Business Capability Map
  type: CapabilityMap
  url: capabilities/fortinet-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/fortinet/authentication/fortinet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortinet-authentication.yml
- group: design
  href: https://artifacts.apis.io/fortinet/rules/fortinet-rules.yml
  title: ''
  type: Spectral
  url: rules/fortinet-rules.yml
- group: design
  href: https://artifacts.apis.io/fortinet/json-ld/fortinet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortinet-context.jsonld
- group: design
  href: https://artifacts.apis.io/fortinet/vocabulary/fortinet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fortinet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fortinet/data-model/fortinet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortinet-data-model.yml
- group: design
  href: https://artifacts.apis.io/fortinet/conformance/fortinet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortinet-conformance.yml
- group: build
  href: https://artifacts.apis.io/fortinet/packages/fortinet-packages.yml
  title: ''
  type: SDKs
  url: packages/fortinet-packages.yml
- group: build
  href: https://artifacts.apis.io/fortinet/packages/fortinet-packages.yml
  title: ''
  type: Packages
  url: packages/fortinet-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.fortinet.com/products/management/fortiportal
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fortinet.com/
- group: auth
  title: ''
  type: Security
  url: https://www.fortiguard.com/psirt_policy
- group: agent
  href: https://artifacts.apis.io/fortinet/llms/fortinet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortinet-llms.txt
- group: auth
  href: https://artifacts.apis.io/fortinet/well-known/fortinet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortinet-security.txt
- group: auth
  href: https://artifacts.apis.io/fortinet/well-known/fortinet-fortinet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortinet-fortinet-security.txt
- group: agent
  href: https://artifacts.apis.io/fortinet/well-known/fortinet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortinet-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortinet/hosts/fortinet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortinet-hosts.yml
- group: build
  href: https://artifacts.apis.io/fortinet/integrations/fortinet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fortinet-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.fortinet.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://www.fortinet.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortinet.com/corporate/about-us/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fortinet.com/corporate/about-us/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fortinet.com/solutions/cloud-security/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fortinet.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fortinet.com/
- group: commercial
  href: https://artifacts.apis.io/fortinet/plans/fortinet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortinet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fortinet/rate-limits/fortinet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortinet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fortinet/finops/fortinet-finops.yml
  title: ''
  type: FinOps
  url: finops/fortinet-finops.yml
- group: auth
  href: https://artifacts.apis.io/fortinet/security/fortinet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fortinet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fortinet/security/fortinet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortinet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fortinet/security/fortinet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortinet-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortinet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fortinet
- group: company
  title: ''
  type: Website
  url: https://www.fortinet.com
- group: company
  title: ''
  type: Blog
  url: https://feeds.fortinet.com/fortinet/blogs
created: '2026-04-19'
description: Fortinet is a global leader in cybersecurity solutions and services, offering a broad portfolio that includes next‑generation firewalls, secure SD‑WAN, AI‑driven threat intelligence, and cloud security platforms. Its APIs enable programmatic access to FortiOS, FortiGuard services, and management tools, allowing enterprises and partners to automate provisioning, retrieve security events, and integrate Fortinet capabilities into custom workflows. The company serves organizations worldwide across sectors such as finance, healthcare, and government, emphasizing high‑performance, scalable protection against evolving cyber threats.
finops:
- has_sources: true
  method: generated
  name: Fortinet Finops
  primary_unit: ''
  service_category: Cybersecurity / Networking
  slug: fortinet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortinet.png
json_schemas:
- name: GetPubLookuptableLookuptableidDataResponse
  property_count: 4
  slug: fortinet-get-pub-lookuptable-lookuptableid-data-response
- name: GetPubLookuptableResponse
  property_count: 14
  slug: fortinet-get-pub-lookuptable-response
- name: PostPhoenixRestWatchlistEntryActiveRequest
  property_count: 4
  slug: fortinet-post-phoenix-rest-watchlist-entry-active-request
- name: PostPhoenixRestWatchlistEntryLastseenRequest
  property_count: 4
  slug: fortinet-post-phoenix-rest-watchlist-entry-lastseen-request
- name: PostPubLookuptableLookuptableidImportRequest
  property_count: 6
  slug: fortinet-post-pub-lookuptable-lookuptableid-import-request
- name: PostPubLookuptableRequest
  property_count: 7
  slug: fortinet-post-pub-lookuptable-request
jsonld:
- class_count: 29
  name: Fortinet Context
  property_count: 34
  slug: fortinet-context
layout: provider
modified: '2026-04-19'
name: Fortinet
nav: Providers
network: true
overview: 'Fortinet is listed with 1 API on the [APIs.io](https://apis.io/) network: FortiSIEM REST API. Tagged areas include Cybersecurity, Networking, Firewall, Cloud Security, and Artificial Intelligence.


  The Fortinet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fortinet''s developer surface includes authentication, support, getting-started guide, documentation, engineering blog, and 30 more developer resources.'
plans:
- name: Fortinet Plans Pricing
  plan_count: 3
  slug: fortinet-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Fortinet Rate Limits
  slug: fortinet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Fortinet API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: fortinet-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 62.8
    discoverability: 87.5
    operational_transparency: 19.0
  previous_composite: 43.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortinet/fortinet-2026-06-20T181441.png
security:
- kind: authentication
  name: Fortinet Authentication
  slug: fortinet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fortinet Domain Security
  slug: fortinet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fortinet Vulnerability Disclosure
  slug: fortinet-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fortinet Trust Center
  slug: fortinet-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: fortinet
tags:
- Cybersecurity
- Networking
- Firewall
- Cloud Security
- Artificial Intelligence
website: https://www.fortinet.com
---
