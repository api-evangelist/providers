---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Google Anthos Agentic Access
  operation_count: 79
  slug: google-anthos-agentic-access
  summary_line: 79 operations · 42 acting
api_count: 2
apis:
- description: The Anthos Multicloud API provides programmatic access to manage Anthos clusters running on other public clouds such as AWS and Azure. Developers can use the API to create, update, and delete attached
  name: Anthos Multicloud API
  slug: anthos-multicloud-api
- baseURL: https://gkeonprem.googleapis.com
  baseurl_source: declared
  description: The Anthos Projects API from Google Anthos — 62 operation(s) for anthos projects.
  name: Google Anthos Anthos Projects API
  slug: google-anthos-projects-api
artifact_total: 24
collections:
- collection_type: open
  name: Google Anthos Google GKE On-Prem API
  slug: open-gke-on-prem-api
- collection_type: open
  name: Google Anthos Google GKE On-Prem BareMetalClusters API
  slug: open-google-anthos-baremetalclusters-api
- collection_type: open
  name: Google Anthos Google GKE On-Prem BareMetalClusters VmwareClusters API
  slug: open-google-anthos-vmwareclusters-api
- collection_type: open
  name: Google Anthos Google GKE On-Prem BareMetalClusters VmwareNodePools API
  slug: open-google-anthos-vmwarenodepools-api
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-16334756:1794444104505970
- group: design
  href: https://artifacts.apis.io/google-anthos/rules/google-anthos-rules.yml
  title: ''
  type: Spectral
  url: rules/google-anthos-rules.yml
- group: design
  href: https://artifacts.apis.io/google-anthos/rules/google-anthos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-anthos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-anthos/vocabulary/google-anthos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-anthos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-anthos/data-model/google-anthos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-anthos-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-anthos/cli/google-anthos-cli.yml
  title: ''
  type: CLI
  url: cli/google-anthos-cli.yml
- group: design
  href: https://artifacts.apis.io/google-anthos/errors/google-anthos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-anthos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-anthos/conformance/google-anthos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-anthos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-anthos/llms/google-anthos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-anthos-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-anthos/well-known/google-anthos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-anthos-security.txt
- group: agent
  href: https://artifacts.apis.io/google-anthos/well-known/google-anthos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-anthos-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-anthos/hosts/google-anthos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-anthos-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-anthos/packages/google-anthos-packages.yml
  title: ''
  type: SDKs
  url: packages/google-anthos-packages.yml
- group: build
  href: https://artifacts.apis.io/google-anthos/packages/google-anthos-packages.yml
  title: ''
  type: Packages
  url: packages/google-anthos-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/kubernetes-engine/enterprise/docs/deployment-options
- group: commercial
  href: https://artifacts.apis.io/google-anthos/plans/google-anthos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-anthos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-anthos/rate-limits/google-anthos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-anthos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-anthos/finops/google-anthos-finops.yml
  title: ''
  type: FinOps
  url: finops/google-anthos-finops.yml
- group: other
  href: https://artifacts.apis.io/google-anthos/capabilities/google-anthos-capability-edges.yml
  title: Google Anthos Business Capability Map
  type: CapabilityMap
  url: capabilities/google-anthos-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-anthos/agentic-access/google-anthos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-anthos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-anthos/security/google-anthos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-anthos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-anthos/security/google-anthos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-anthos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-anthos/authentication/google-anthos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-anthos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-anthos/scopes/google-anthos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-anthos-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/anthos/docs/setup/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/anthos/pricing
- group: design
  href: https://artifacts.apis.io/google-anthos/json-ld/google-anthos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-anthos-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google Anthos is a managed application platform that extends Google Cloud services and engineering practices to hybrid and multi-cloud environments. Built on Kubernetes, Anthos enables consistent development and operations across on-premises data centers, Google Cloud, and other public clouds like AWS and Azure, with centralized management, policy enforcement, and service mesh capabilities.
finops:
- has_sources: false
  method: generated
  name: Google Anthos Finops
  primary_unit: request
  service_category: API
  slug: google-anthos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-anthos.png
json_schemas:
- name: BareMetalAdminCluster
  property_count: 29
  slug: google-anthos-bare-metal-admin-cluster
- name: BareMetalCluster
  property_count: 33
  slug: google-anthos-bare-metal-cluster
- name: Google Anthos On-Prem Cluster
  property_count: 11
  slug: google-anthos-cluster
- name: Policy
  property_count: 3
  slug: google-anthos-policy
- name: VmwareAdminCluster
  property_count: 30
  slug: google-anthos-vmware-admin-cluster
- name: VmwareCluster
  property_count: 33
  slug: google-anthos-vmware-cluster
- name: VmwareNodePool
  property_count: 15
  slug: google-anthos-vmware-node-pool
jsonld:
- class_count: 0
  name: Google Anthos Context
  property_count: 3
  slug: google-anthos-context
layout: provider
modified: '2026-11-11'
name: Google Anthos
nav: Providers
network: true
overview: 'Google Anthos is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Anthos Projects API, and 1 more. Tagged areas include Container Platform, Hybrid Cloud, Kubernetes, Multi-Cloud, and On-Premises.


  The Google Anthos catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Anthos'' developer surface includes sandbox, CLI, support, documentation, authentication, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: Google Anthos Plans Pricing
  plan_count: 3
  slug: google-anthos-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Google Anthos Rate Limits
  slug: google-anthos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Anthos — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-anthos-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Anthos API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 9
  slug: google-anthos-rules
scopes:
- name: Google Anthos Scopes
  scope_count: 1
  slug: google-anthos-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.2
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 65.1
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-anthos/google-anthos-2026-06-20T182013.png
security:
- kind: authentication
  name: Google Anthos Authentication
  slug: google-anthos-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Anthos Domain Security
  slug: google-anthos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Anthos Vulnerability Disclosure
  slug: google-anthos-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-anthos
tags:
- Container Platform
- Hybrid Cloud
- Kubernetes
- Multi-Cloud
- On-Premises
- Service Mesh
website: https://www.google.com/
---
