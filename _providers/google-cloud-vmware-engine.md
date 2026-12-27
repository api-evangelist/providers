---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 3
  name: Google Cloud VMware Engine Agentic Access
  operation_count: 103
  slug: google-cloud-vmware-engine-agentic-access
  summary_line: 103 operations · 54 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://vmwareengine.googleapis.com
  baseurl_source: declared
  description: The Cloud Vmware Engine Projects API from Google Cloud VMware Engine — 65 operation(s) for cloud vmware engine projects.
  name: Google Cloud VMware Engine Cloud Vmware Engine Projects API
  slug: google-cloud-vmware-engine-projects-api
artifact_total: 24
collections:
- collection_type: open
  name: Google Cloud VMware Engine Clusters API
  slug: open-google-cloud-vmware-engine-clusters-api
- collection_type: open
  name: Google Cloud VMware Engine Clusters NetworkPolicies API
  slug: open-google-cloud-vmware-engine-networkpolicies-api
- collection_type: open
  name: Google Cloud VMware Engine Clusters PrivateClouds API
  slug: open-google-cloud-vmware-engine-privateclouds-api
- collection_type: open
  name: Google Cloud VMware Engine API
  slug: open-vmwareengine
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794451875452171
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/rules/google-cloud-vmware-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vmware-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/rules/google-cloud-vmware-engine-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vmware-engine-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/json-ld/google-cloud-vmware-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-vmware-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/vocabulary/google-cloud-vmware-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-vmware-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/data-model/google-cloud-vmware-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-vmware-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vmware-engine/cli/google-cloud-vmware-engine-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-vmware-engine-cli.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/conventions/google-cloud-vmware-engine-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-vmware-engine-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/conventions/google-cloud-vmware-engine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-vmware-engine-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/lifecycle/google-cloud-vmware-engine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-vmware-engine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/errors/google-cloud-vmware-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-vmware-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/conformance/google-cloud-vmware-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-vmware-engine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vmware-engine/llms/google-cloud-vmware-engine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-vmware-engine-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-vmware-engine/well-known/google-cloud-vmware-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-vmware-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vmware-engine/hosts/google-cloud-vmware-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-vmware-engine-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vmware-engine/packages/google-cloud-vmware-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-vmware-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vmware-engine/packages/google-cloud-vmware-engine-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-vmware-engine-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vmware-engine/plans/google-cloud-vmware-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-vmware-engine-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vmware-engine/finops/google-cloud-vmware-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-vmware-engine-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vmware-engine/capabilities/google-cloud-vmware-engine-capability-edges.yml
  title: Google Cloud VMware Engine Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-vmware-engine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/vmware-engine
- group: agent
  href: https://artifacts.apis.io/google-cloud-vmware-engine/agentic-access/google-cloud-vmware-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-vmware-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vmware-engine/security/google-cloud-vmware-engine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-vmware-engine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vmware-engine/security/google-cloud-vmware-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-vmware-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vmware-engine/authentication/google-cloud-vmware-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-vmware-engine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vmware-engine/scopes/google-cloud-vmware-engine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-vmware-engine-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/vmware-engine/docs/quickstart-prerequisites
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/vmware-engine/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/vmware-engine/docs/reference/rest
- group: operate
  title: ''
  type: Support
  url: https://docs.cloud.google.com/vmware-engine/docs/getting-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: SLA
  url: https://cloud.google.com/vmware-engine/sla
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cloud.google.com/vmware-engine/docs/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/vmware-engine/pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-vmware-engine/json-ld/vmwareengine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vmwareengine-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/vmware-engine-release-notes.xml
created: '2026-03-13'
description: Google Cloud VMware Engine is a fully managed service that lets you run VMware workloads natively on Google Cloud infrastructure. It provides dedicated, single-tenant VMware SDDC environments with vSphere, vSAN, NSX-T, and HCX, enabling seamless migration and management of VMware-based applications in the cloud.
finops:
- has_sources: false
  method: generated
  name: Google Cloud VMware Engine Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-vmware-engine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-vmware-engine.png
json_schemas:
- name: ExternalAccessRule
  property_count: 13
  slug: google-cloud-vmware-engine-external-access-rule
- name: NetworkPeering
  property_count: 16
  slug: google-cloud-vmware-engine-network-peering
- name: Policy
  property_count: 4
  slug: google-cloud-vmware-engine-policy
- name: PrivateCloud
  property_count: 15
  slug: google-cloud-vmware-engine-private-cloud
- name: PrivateConnection
  property_count: 13
  slug: google-cloud-vmware-engine-private-connection
- name: Upgrade
  property_count: 15
  slug: google-cloud-vmware-engine-upgrade
- name: Google Cloud VMware Engine Private Cloud
  property_count: 8
  slug: vmwareengine-privatecloud
jsonld:
- class_count: 95
  name: Google Cloud Vmware Engine Context
  property_count: 207
  slug: google-cloud-vmware-engine-context
- class_count: 8
  name: Vmwareengine Context
  property_count: 3
  slug: vmwareengine-context
layout: provider
modified: '2026-05-19'
name: Google Cloud VMware Engine
nav: Providers
network: true
overview: 'Google Cloud VMware Engine is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Vmware Engine Projects API. Tagged areas include Compute, Google Cloud, Migration, Private Cloud, and Virtualization.


  The Google Cloud VMware Engine catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud VMware Engine''s developer surface includes sandbox, CLI, authentication, getting-started guide, documentation, API reference, support, and 37 more developer resources.'
plans:
- name: Google Cloud VMware Engine Plans Pricing
  plan_count: 27
  slug: google-cloud-vmware-engine-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Google Cloud VMware Engine Rate Limits
  slug: google-cloud-vmware-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud VMware Engine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-vmware-engine-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud VMware Engine API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-vmware-engine-rules
scopes:
- name: Google Cloud VMware Engine Scopes
  scope_count: 1
  slug: google-cloud-vmware-engine-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.6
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
    base: 65.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.59
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 79.1
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 68.6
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
screenshot: https://apis.io/screenshots/google-cloud-vmware-engine/google-cloud-vmware-engine-2026-06-20T182153.png
security:
- kind: authentication
  name: Google Cloud VMware Engine Authentication
  slug: google-cloud-vmware-engine-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud VMware Engine Domain Security
  slug: google-cloud-vmware-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud VMware Engine Vulnerability Disclosure
  slug: google-cloud-vmware-engine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-vmware-engine
tags:
- Compute
- Google Cloud
- Migration
- Private Cloud
- Virtualization
- VMware
website: https://cloud.google.com/vmware-engine
---
