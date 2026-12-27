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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{virtual_controller_ip}/api
  baseurl_source: declared
  description: Self-hosted REST API served by every HPE SimpliVity / OmniStack Virtual Controller on port 443 at https://[Virtual Controller IP address]/api. It manages backups, datastores, hosts, OmniStack clusters
  name: HPE OmniStack REST API
  slug: hpe-omnistack-rest-api
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/simplivity-com/integrations/simplivity-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplivity-com-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/rules/simplivity-com-rules.yml
  title: ''
  type: Spectral
  url: rules/simplivity-com-rules.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/json-ld/simplivity-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplivity-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplivity-com/vocabulary/simplivity-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplivity-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplivity-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/data-model/simplivity-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplivity-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/simplivity-com/changelog/simplivity-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplivity-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/conventions/simplivity-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplivity-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simplivity-com/authentication/simplivity-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplivity-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.hpe.com/platform/hpe-simplivity/whats-new/
- group: design
  href: https://artifacts.apis.io/simplivity-com/lifecycle/simplivity-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplivity-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/errors/simplivity-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplivity-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simplivity-com/conformance/simplivity-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplivity-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/simplivity-com/hosts/simplivity-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplivity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplivity-com/vendors/simplivity-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplivity-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplivity-com/packages/simplivity-com-packages.yml
  title: ''
  type: SDKs
  url: packages/simplivity-com-packages.yml
- group: build
  href: https://artifacts.apis.io/simplivity-com/packages/simplivity-com-packages.yml
  title: ''
  type: Packages
  url: packages/simplivity-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.hpe.com/hpesc/public/home
- group: auth
  href: https://artifacts.apis.io/simplivity-com/security/simplivity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplivity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.hpe.com/platform/hpe-simplivity/home/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hpe.com/platform/hpe-simplivity/home/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hpe.com/platform/hpe-simplivity/home/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hpe.com/platform/hpe-simplivity/interactive-rest-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hpe.com/platform/hpe-simplivity/sample-code/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplivity
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://community.hpe.com/api/mcp
  - status: 200
    url: https://developer.hpe.com/platform/hpe-simplivity/home/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: 'SimpliVity built hyperconverged infrastructure: the OmniStack software and Virtual Controller that combine compute, storage, backup and data-efficiency services on x86 servers. The product is now sold by Hewlett Packard Enterprise as HPE SimpliVity, and its programmable surface is the HPE OmniStack REST API, a self-hosted OAuth 2-secured REST service that runs on every Virtual Controller and lets integrators gather information about, configure, back up, restore and troubleshoot OmniStack hosts, clusters, datastores, policies and virtual machines across a federation. HPE publishes the API documentation on the HPE Developer Portal along with official Python, Go, Ansible and PowerShell client libraries.'
json_schemas:
- name: GetApiBackupsResponse
  property_count: 4
  slug: simplivity-com-get-api-backups-response
- name: GetApiHosts422Ac72F84376E09Eb446Ffc8Bde0AadCapacityResponse
  property_count: 1
  slug: simplivity-com-get-api-hosts422-ac72-f84376-e09-eb446-ffc8-bde0-aad-capacity-response
- name: GetApiOauthTokenResponse
  property_count: 5
  slug: simplivity-com-get-api-oauth-token-response
- name: GetApiOmnistackClustersF25Bc244E70F4Ffb833DE797Bc2Bc231Metri
  property_count: 1
  slug: simplivity-com-get-api-omnistack-clusters-f25-bc244-e70-f4-ffb833-de797-bc2-bc231-metri
- name: GetApiVersionResponse
  property_count: 2
  slug: simplivity-com-get-api-version-response
- name: GetPoliciesResponse
  property_count: 1
  slug: simplivity-com-get-policies-response
jsonld:
- class_count: 9
  name: Simplivity Com Context
  property_count: 17
  slug: simplivity-com-context
layout: provider
modified: '2026-12-23'
name: SimpliVity
nav: Providers
network: true
overview: 'SimpliVity is listed with 1 API on the [APIs.io](https://apis.io/) network: HPE OmniStack REST API. Tagged areas include Company, Hyperconverged Infrastructure, Storage, Backup, and Virtualization.


  The SimpliVity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimpliVity''s developer surface includes changelog, authentication, support, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: SimpliVity Plans Pricing
  plan_count: 0
  slug: simplivity-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: SimpliVity Rate Limits
  slug: simplivity-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SimpliVity API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: simplivity-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 31.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.0
    developer_ergonomics: 62.2
    discoverability: 62.5
    operational_transparency: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SimpliVity Authentication
  slug: simplivity-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SimpliVity Domain Security
  slug: simplivity-com-domain-security
  summary_line: DMARC
skill_count: 2
skills:
- name: capacity-and-metrics
  slug: simplivity-com-capacity-and-metrics
  url: https://artifacts.apis.io/simplivity-com/skills/simplivity-com-capacity-and-metrics.md
- name: restore-vm-from-backup
  slug: simplivity-com-restore-vm-from-backup
  url: https://artifacts.apis.io/simplivity-com/skills/simplivity-com-restore-vm-from-backup.md
slug: simplivity-com
tags:
- Company
- Hyperconverged Infrastructure
- Storage
- Backup
- Virtualization
- Data Center
- HPE
website: https://developer.hpe.com/platform/hpe-simplivity/home/
---
