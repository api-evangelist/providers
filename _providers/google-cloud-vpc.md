---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 2
  name: Google Cloud VPC Agentic Access
  operation_count: 188
  slug: google-cloud-vpc-agentic-access
  summary_line: 188 operations · 95 acting · 2 human-in-the-loop
api_count: 6
apis:
- baseURL: https://servicenetworking.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud VPC — 3 operation(s) for operations.
  name: Google Cloud VPC Operations API
  slug: google-cloud-vpc-operations-api
- baseURL: https://networkmanagement.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud VPC — 7 operation(s) for organizations.
  name: Google Cloud VPC Organizations API
  slug: google-cloud-vpc-organizations-api
- baseURL: https://networkconnectivity.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud VPC — 95 operation(s) for projects.
  name: Google Cloud VPC Projects API
  slug: google-cloud-vpc-projects-api
- baseURL: https://servicenetworking.googleapis.com
  baseurl_source: declared
  description: The Services API from Google Cloud VPC — 22 operation(s) for services.
  name: Google Cloud VPC Services API
  slug: google-cloud-vpc-services-api
artifact_total: 22
collections:
- collection_type: open
  name: Google Cloud VPC Firewalls API
  slug: open-google-cloud-vpc-firewalls-api
- collection_type: open
  name: Google Cloud VPC Firewalls Networks API
  slug: open-google-cloud-vpc-networks-api
- collection_type: open
  name: Google Cloud VPC Firewalls Routes API
  slug: open-google-cloud-vpc-routes-api
- collection_type: open
  name: Google Cloud VPC Firewalls Subnetworks API
  slug: open-google-cloud-vpc-subnetworks-api
- collection_type: open
  name: Google Cloud VPC API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/rules/google-cloud-vpc-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vpc-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/rules/google-cloud-vpc-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vpc-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/json-ld/google-cloud-vpc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-vpc-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/vocabulary/google-cloud-vpc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-vpc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/data-model/google-cloud-vpc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-vpc-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vpc/cli/google-cloud-vpc-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-vpc-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-vpc/changelog/google-cloud-vpc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-vpc-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/lifecycle/google-cloud-vpc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-vpc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/errors/google-cloud-vpc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-vpc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/conformance/google-cloud-vpc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-vpc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vpc/llms/google-cloud-vpc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-vpc-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-vpc/mcp/google-cloud-vpc-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-vpc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vpc/mcp/google-cloud-vpc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-vpc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vpc/well-known/google-cloud-vpc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-vpc-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-vpc/well-known/google-cloud-vpc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-vpc-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vpc/hosts/google-cloud-vpc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-vpc-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vpc/packages/google-cloud-vpc-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-vpc-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vpc/packages/google-cloud-vpc-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-vpc-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794451876238438
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vpc/finops/google-cloud-vpc-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-vpc-finops.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-vpc/rate-limits/google-cloud-vpc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-vpc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vpc/plans/google-cloud-vpc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-vpc-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-vpc/capabilities/google-cloud-vpc-capability-edges.yml
  title: Google Cloud VPC Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-vpc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vpc/agentic-access/google-cloud-vpc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-vpc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vpc/security/google-cloud-vpc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-vpc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vpc/security/google-cloud-vpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-vpc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vpc/authentication/google-cloud-vpc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-vpc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vpc/scopes/google-cloud-vpc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-vpc-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/vpc/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/vpc/network-pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-vpc/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/vpc-release-notes.xml
created: '2026-03-13'
description: Google Cloud Virtual Private Cloud (VPC) provides networking functionality for Google Cloud resources, enabling you to create and manage virtual networks, subnets, firewall rules, and routes for secure and isolated cloud networking.
finops:
- has_sources: true
  method: derived
  name: Google Cloud VPC Finops
  primary_unit: 1 gibibyte
  service_category: ''
  slug: google-cloud-vpc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-vpc.png
jsonld:
- class_count: 120
  name: Google Cloud Vpc Context
  property_count: 285
  slug: google-cloud-vpc-context
layout: provider
mcp_servers:
- description: Remote MCP server at networkmanagement.googleapis.com requiring OAuth; 4 tools listed.
  name: Google Cloud VPC MCP (Network Intelligence Center remote MCP server)
  slug: google-cloud-vpc-mcp-network-intelligence-center-remote-mcp-server
modified: '2026-05-19'
name: Google Cloud VPC
nav: Providers
network: true
overview: 'Google Cloud VPC publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Operations API, Organizations API, Projects API, and 1 more. Tagged areas include Firewall, Google Cloud, Networking, Virtual Networks, and VPC.


  The Google Cloud VPC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud VPC''s developer surface includes CLI, changelog, sandbox, documentation, authentication, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Google Cloud VPC Plans Pricing
  plan_count: 23
  slug: google-cloud-vpc-plans-pricing
- name: Google Cloud VPC Price Estimates
  plan_count: 0
  slug: google-cloud-vpc-price-estimates
random_paper: 31
rate_limits:
- limit_count: 3
  name: Google Cloud VPC Rate Limits
  slug: google-cloud-vpc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud VPC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-vpc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud VPC API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 7
  slug: google-cloud-vpc-rules
scopes:
- name: Google Cloud VPC Scopes
  scope_count: 2
  slug: google-cloud-vpc-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.08
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.2
    catalog_earned_first_party: 24.0
    catalog_gap: 25.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 67.4
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-vpc/google-cloud-vpc-2026-06-20T182148.png
security:
- kind: authentication
  name: Google Cloud VPC Authentication
  slug: google-cloud-vpc-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud VPC Domain Security
  slug: google-cloud-vpc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud VPC Vulnerability Disclosure
  slug: google-cloud-vpc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-vpc
tags:
- Firewall
- Google Cloud
- Networking
- Virtual Networks
- VPC
website: https://www.google.com/
---
