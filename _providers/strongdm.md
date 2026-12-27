---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.strongdm.com
  baseurl_source: declared
  description: The StrongDM control-plane API for automating management of resources, accounts, roles, access grants, gateways, relays, secret stores, and audit logs. The transport is gRPC with request signing; Stro
  name: StrongDM Admin API
  phrasing_intents:
  - id: get_admin_resources_clouds_aws_md
    intent: Get the AWS cloud documentation page
    question: What does the AWS cloud page in the admin docs cover?
  - id: get_admin_resources_clusters_clusterid
    intent: Get an EKS cluster's documentation
    question: How do I add an EKS cluster to StrongDM?
  - id: get_admin_resources_datasources_db2i_md
    intent: Get the Db2i datasource documentation
    question: How do I add Db2i as a datasource?
  - id: get_admin_resources_resourceid
    intent: Ask a question about a cloud resource
    question: Is there a way to ask a question about a cloud resource and get a tailored answer back?
  phrasing_ops: 4
  slug: strongdm-admin-api
- baseURL: https://app.strongdm.com
  baseurl_source: declared
  description: The Admin API from StrongDM — 4 operation(s) for admin.
  name: StrongDM Admin API
  phrasing_intents:
  - id: get_admin_resources_clouds_aws_md
    intent: Get the AWS cloud documentation page
    question: What does the AWS cloud page in the admin docs cover?
  - id: get_admin_resources_clusters_clusterid
    intent: Get an EKS cluster's documentation
    question: How do I add an EKS cluster to StrongDM?
  - id: get_admin_resources_datasources_db2i_md
    intent: Get the Db2i datasource documentation
    question: How do I add Db2i as a datasource?
  - id: get_admin_resources_resourceid
    intent: Ask a question about a cloud resource
    question: Is there a way to ask a question about a cloud resource and get a tailored answer back?
  phrasing_ops: 4
  slug: strongdm-admin-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/strongdm/plans/strongdm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strongdm-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://discover.strongdm.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/strongdm/security/strongdm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strongdm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strongdm/security/strongdm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strongdm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.strongdm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.strongdm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strongdm.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strongdm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strongdm.com/
- group: company
  title: ''
  type: Blog
  url: https://www.strongdm.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strongdm.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.strongdm.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.strongdm.com/app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strongdm
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strongdm.com/
- group: build
  href: https://artifacts.apis.io/strongdm/packages/strongdm-packages.yml
  title: ''
  type: Packages
  url: packages/strongdm-packages.yml
- group: build
  href: https://artifacts.apis.io/strongdm/packages/strongdm-packages.yml
  title: ''
  type: SDKs
  url: packages/strongdm-packages.yml
- group: build
  href: https://artifacts.apis.io/strongdm/cli/strongdm-cli.yml
  title: ''
  type: CLI
  url: cli/strongdm-cli.yml
- group: auth
  href: https://artifacts.apis.io/strongdm/authentication/strongdm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strongdm-authentication.yml
- group: design
  href: https://artifacts.apis.io/strongdm/conventions/strongdm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strongdm-conventions.yml
- group: operate
  href: https://artifacts.apis.io/strongdm/rate-limits/strongdm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strongdm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/strongdm/lifecycle/strongdm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strongdm-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/strongdm/changelog/strongdm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strongdm-changelog.yml
- group: design
  href: https://artifacts.apis.io/strongdm/conformance/strongdm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strongdm-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.strongdm.com/
- group: agent
  href: https://artifacts.apis.io/strongdm/llms/strongdm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strongdm-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strongdm/agentic-auth
created: '2026-07-17'
description: StrongDM is a Zero Trust Privileged Access Management (PAM) platform that brokers and governs access to infrastructure — databases, servers, Kubernetes clusters, cloud resources, network devices, and internal web apps — through a central control plane. It enforces policy and authorization continuously with adaptive action controls, full session recording and audit, and no standing privileges. Automation is exposed through the StrongDM Admin API, a gRPC-based control-plane API that first-party SDKs (Go, Java, Python, Ruby, C#) wrap with REST-like ergonomics and request signing, plus a Terraform provider and the sdm command-line client. This profile was enriched by the API Evangelist pipeline from StrongDM's public developer surface.
finops:
- has_sources: true
  method: derived
  name: StrongDM Finops
  primary_unit: ''
  service_category: ''
  slug: strongdm-finops
  template: true
image: https://www.strongdm.com/hubfs/strongdm-logo.svg
json_schemas:
- name: GetAdminResourcesResourceidResponse
  property_count: 1
  slug: strongdm-get-admin-resources-resourceid-response
jsonld:
- class_count: 1
  name: Strongdm Context
  property_count: 1
  slug: strongdm-context
layout: provider
modified: '2026-10-06'
name: StrongDM
nav: Providers
network: true
overview: 'StrongDM is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Admin API, and 1 more. Tagged areas include Company, Security, Privileged Access Management, Zero Trust, and Identity and Access Management.


  The StrongDM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StrongDM''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: StrongDM Plans Pricing
  plan_count: 3
  slug: strongdm-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: StrongDM Rate Limits
  slug: strongdm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: StrongDM API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: strongdm-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 45.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.5
    catalog_earned_first_party: 24.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 16.7
    developer_ergonomics: 71.4
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 45.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/strongdm/strongdm-2026-09-02T161023.png
security:
- kind: authentication
  name: StrongDM Authentication
  slug: strongdm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: StrongDM Domain Security
  slug: strongdm-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: StrongDM Trust Center
  slug: strongdm-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: strongdm
tags:
- Company
- Security
- Privileged Access Management
- Zero Trust
- Identity and Access Management
- Identity
- Infrastructure
- Audit
- Compliance
- DevOps
website: https://www.strongdm.com/
---
