---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{tvm_address}:8780/v1/{tenant_id}
  baseurl_source: declared
  description: REST API of the Trilio for OpenStack workload manager (WLM), documented in the Trilio API Guide, for managing backup targets and target types, workloads, snapshots, restores, file search, snapshot mou
  name: Trilio for OpenStack API
  slug: trilio-for-openstack-api
artifact_total: 18
common:
- group: design
  href: https://artifacts.apis.io/triliodata/rules/triliodata-rules.yml
  title: ''
  type: Spectral
  url: rules/triliodata-rules.yml
- group: design
  href: https://artifacts.apis.io/triliodata/json-ld/triliodata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/triliodata-context.jsonld
- group: design
  href: https://artifacts.apis.io/triliodata/vocabulary/triliodata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/triliodata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/triliodata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/triliodata/data-model/triliodata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/triliodata-data-model.yml
- group: build
  href: https://artifacts.apis.io/triliodata/cli/triliodata-cli.yml
  title: ''
  type: CLI
  url: cli/triliodata-cli.yml
- group: operate
  href: https://artifacts.apis.io/triliodata/changelog/triliodata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/triliodata-changelog.yml
- group: design
  href: https://artifacts.apis.io/triliodata/conventions/triliodata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triliodata-conventions.yml
- group: auth
  href: https://artifacts.apis.io/triliodata/authentication/triliodata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triliodata-authentication.yml
- group: design
  href: https://artifacts.apis.io/triliodata/lifecycle/triliodata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/triliodata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/triliodata/conformance/triliodata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triliodata-conformance.yml
- group: other
  href: https://artifacts.apis.io/triliodata/overlays/triliodata-trilio-for-openstack-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triliodata-trilio-for-openstack-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/triliodata/llms/triliodata-openstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triliodata-openstack-llms.txt
- group: agent
  href: https://artifacts.apis.io/triliodata/llms/triliodata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triliodata-llms.txt
- group: agent
  href: https://artifacts.apis.io/triliodata/llms/triliodata-kubernetes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triliodata-kubernetes-llms.txt
- group: build
  href: https://artifacts.apis.io/triliodata/mcp/triliodata-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/triliodata-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/triliodata/mcp/triliodata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/triliodata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/triliodata/well-known/triliodata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triliodata-well-known.yml
- group: other
  href: https://artifacts.apis.io/triliodata/hosts/triliodata-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/triliodata-hosts.yml
- group: build
  href: https://artifacts.apis.io/triliodata/integrations/triliodata-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/triliodata-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/triliodata/vendors/triliodata-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/triliodata-vendors.yml
- group: build
  href: https://artifacts.apis.io/triliodata/packages/triliodata-packages.yml
  title: ''
  type: SDKs
  url: packages/triliodata-packages.yml
- group: build
  href: https://artifacts.apis.io/triliodata/packages/triliodata-packages.yml
  title: ''
  type: Packages
  url: packages/triliodata-packages.yml
- group: auth
  href: https://artifacts.apis.io/triliodata/security/triliodata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triliodata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trilio.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trilio.io/trilio-data
- group: company
  title: ''
  type: Blog
  url: https://trilio.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://trilio.io/customer-support/
- group: operate
  title: ''
  type: Contact
  url: https://trilio.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trilioData
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trilio
- group: other
  title: ''
  type: Leadership
  url: https://trilio.io/new-team/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trilio.io/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trilio.io/privacy-policy/
created: '2026-12-23'
description: Trilio (legal entity TrilioData, Inc.) provides enterprise backup, recovery and disaster recovery software for cloud-native and open infrastructure, including Trilio for Kubernetes (with Red Hat OpenShift), Trilio for OpenStack and Trilio for Red Hat Virtualization. Its application-centric data protection offers per-application encryption, migration (for example VMware to OpenShift) and avoidance of vendor lock-in.
image: https://trilio.io/wp-content/uploads/2023/05/Hero-Trilio.jpg
json_schemas:
- name: PostBackupTargetTypesRequest
  property_count: 7
  slug: triliodata-post-backup-target-types-request
- name: PostBackupTargetsRequest
  property_count: 10
  slug: triliodata-post-backup-targets-request
- name: PostSearchResponse
  property_count: 10
  slug: triliodata-post-search-response
- name: PostSearchSearchidResponse
  property_count: 10
  slug: triliodata-post-search-searchid-response
- name: PostWorkloadsGetListImportReassignRequest
  property_count: 5
  slug: triliodata-post-workloads-get-list-import-reassign-request
- name: PutBackupTargetTypesBackuptargettypeidRequest
  property_count: 7
  slug: triliodata-put-backup-target-types-backuptargettypeid-request
jsonld:
- class_count: 52
  name: Triliodata Context
  property_count: 73
  slug: triliodata-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.trilio.io over streamable HTTP; 3 tools listed.
  name: Trilio MCP Server
  slug: docs-trilio-io-openstack-gitbook-mcp
modified: '2026-12-25'
name: Trilio
nav: Providers
network: true
overview: 'Trilio is listed with 1 API on the [APIs.io](https://apis.io/) network: for OpenStack API. Tagged areas include Company, Backup, Disaster Recovery, Kubernetes, and OpenStack.


  The Trilio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trilio''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, support, and 28 more developer resources.'
plans:
- name: Trilio Plans Pricing
  plan_count: 0
  slug: triliodata-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Trilio Rate Limits
  slug: triliodata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Trilio API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: triliodata-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trilio Authentication
  slug: triliodata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trilio Domain Security
  slug: triliodata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: triliodata-manage-workload-scheduling
  slug: triliodata-manage-workload-scheduling
  url: https://artifacts.apis.io/triliodata/skills/triliodata-manage-workload-scheduling.md
- name: triliodata-protect-a-workload
  slug: triliodata-protect-a-workload
  url: https://artifacts.apis.io/triliodata/skills/triliodata-protect-a-workload.md
- name: triliodata-recover-files-from-a-snapshot
  slug: triliodata-recover-files-from-a-snapshot
  url: https://artifacts.apis.io/triliodata/skills/triliodata-recover-files-from-a-snapshot.md
- name: triliodata-restore-from-a-snapshot
  slug: triliodata-restore-from-a-snapshot
  url: https://artifacts.apis.io/triliodata/skills/triliodata-restore-from-a-snapshot.md
slug: triliodata
tags:
- Company
- Backup
- Disaster Recovery
- Kubernetes
- OpenStack
- OpenShift
- Data Protection
- Cloud-Native
website: https://trilio.io
---
