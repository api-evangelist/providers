---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Rubrik Agentic Access
  operation_count: 4
  slug: rubrik-agentic-access
  summary_line: 4 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Rubrik Security Cloud (RSC) API is a single-endpoint GraphQL API at /api/graphql that exposes the full RSC platform, including SLA domain management and assignment, on-demand backups, recovery ope
  name: Rubrik Security Cloud API
  slug: rubrik-security-cloud-api
- description: REST API exposed by on-premises Rubrik clusters (CDM) with v1, v2, and internal endpoints for managing protected objects, SLA domains, backup jobs, recovery, cluster configuration, events, and reports
  name: Rubrik Cluster API
  slug: rubrik-cluster-api
- description: Fully-supported PowerShell module for automating Rubrik Security Cloud using cmdlets that wrap the underlying GraphQL API.
  name: Rubrik PowerShell Module
  slug: rubrik-powershell-sdk
- description: Terraform provider for managing Rubrik Security Cloud (Polaris) resources as infrastructure-as-code.
  name: Rubrik Polaris Terraform Provider
  slug: rubrik-terraform-provider
- baseURL_template: https://{rsc_fqdn}/api
  baseurl_source: spec_template
  description: The Client Token API from Rubrik — 1 operation(s) for client token.
  name: Rubrik Client Token API
  slug: rubrik-client-token-api
- baseURL_template: https://{rsc_fqdn}/api
  baseurl_source: spec_template
  description: The Session API from Rubrik — 1 operation(s) for session.
  name: Rubrik Session API
  slug: rubrik-session-api
- baseURL_template: https://{rsc_fqdn}/api
  baseurl_source: spec_template
  description: The Oauth API from Rubrik — 1 operation(s) for oauth.
  name: Rubrik OAUTH API
  slug: rubrik-oauth-api
- baseURL_template: https://{rsc_fqdn}/api
  baseurl_source: spec_template
  description: The Graph QL API from Rubrik — 1 operation(s) for graph ql.
  name: Rubrik Graph QL API
  slug: rubrik-graph-ql-api
artifact_total: 21
collections:
- collection_type: open
  name: Rubrik Security Cloud Client Token API
  slug: open-rubrik-client-token-api
- collection_type: open
  name: Rubrik Security Cloud Client Token Graphql API
  slug: open-rubrik-graphql-api
- collection_type: open
  name: Rubrik Security Cloud Client Token Oauth API
  slug: open-rubrik-oauth-api
- collection_type: open
  name: Rubrik Security Cloud Client Token Session API
  slug: open-rubrik-session-api
- collection_type: open
  name: Rubrik Security Cloud API
  slug: open-rubrik
common:
- group: commercial
  href: https://artifacts.apis.io/rubrik/plans/rubrik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rubrik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rubrik/rate-limits/rubrik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rubrik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rubrik/finops/rubrik-finops.yml
  title: ''
  type: FinOps
  url: finops/rubrik-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rubrikinc/rubrik-powershell-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/rubrikinc/rubrik-powershell-sdk/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/rubrikinc/rubrik-powershell-sdk/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/rubrik/agentic-access/rubrik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rubrik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rubrik/security/rubrik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubrik-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rubrik/authentication/rubrik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rubrik-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rubrik.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.rubrik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rubrik.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rubrikinc
- group: other
  title: ''
  type: APIPlayground
  url: https://developer.rubrik.com/Rubrik-Security-Cloud-API/API-playground/
- group: build
  title: ''
  type: SDKs
  url: https://developer.rubrik.com/SDKs-and-Tools/
- group: build
  title: ''
  type: Integrations
  url: https://developer.rubrik.com/Integrations/
- group: operate
  title: ''
  type: Support
  url: https://support.rubrik.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rubrik.com/blog
- group: other
  title: ''
  type: Customers
  url: https://www.rubrik.com/customers
- group: company
  title: ''
  type: Partners
  url: https://www.rubrik.com/partners
- group: company
  title: ''
  type: AboutUs
  url: https://www.rubrik.com/company
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.rubrik.com/
- group: company
  title: ''
  type: Careers
  url: https://www.rubrik.com/company/careers
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.rubrik.com/company/trust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rubrik-inc/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.rubrik.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/rubrik/terms/rubrik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rubrik-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/rubrik/data-license/rubrik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rubrik-data-license.yml
created: '2026-05-23'
description: Rubrik is a Zero Trust data security company that protects enterprise, cloud, and SaaS data with backup, recovery, threat analytics, data security posture management, and cyber recovery workflows through Rubrik Security Cloud (RSC) and on-premises Rubrik clusters. Rubrik publishes a comprehensive developer program including the Rubrik Security Cloud GraphQL API at /api/graphql, the legacy Rubrik Cluster REST API (v1, v2, and internal endpoints), an interactive API Playground, a PowerShell module, a Terraform provider, and Postman collections through the Rubrik Developer Center at developer.rubrik.com.
finops:
- has_sources: false
  method: generated
  name: Rubrik Finops
  primary_unit: ''
  service_category: API
  slug: rubrik-finops
  template: true
graphqls:
- description: The Rubrik Security Cloud (RSC) API is a single-endpoint GraphQL API at /api/graphql that exposes the full RSC platform, including SLA domain management and assignment, on-demand backups, recovery ope
  name: Rubrik GraphQL API
  slug: rubrik-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rubrik.png
layout: provider
modified: '2026-05-23'
name: Rubrik
nav: Providers
network: true
overview: 'Rubrik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Client Token API, Session API, OAUTH API, and 5 more. Tagged areas include Backup, Cyber Recovery, Data Security, Data Security Posture Management, and GraphQL.


  The Rubrik catalog on APIs.io includes 1 Spectral governance ruleset.


  Rubrik''s developer surface includes authentication, documentation, support, engineering blog, and 24 more developer resources.'
plans:
- name: Rubrik Plans Pricing
  plan_count: 1
  slug: rubrik-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Rubrik Rate Limits
  slug: rubrik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Rubrik API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rubrik-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: -1.2
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rubrik/rubrik-2026-06-20T193244.png
security:
- kind: authentication
  name: Rubrik Authentication
  slug: rubrik-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rubrik Domain Security
  slug: rubrik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubrik
tags:
- Backup
- Cyber Recovery
- Data Security
- Data Security Posture Management
- GraphQL
- Ransomware Recovery
- REST API
- SaaS Protection
- Threat Analytics
- Zero Trust
website: https://www.rubrik.com/
---
