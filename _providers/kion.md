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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 6
  name: Kion Agentic Access
  operation_count: 126
  slug: kion-agentic-access
  summary_line: 126 operations · 73 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage cloud accounts across AWS, Azure, GCP, and OCI
  name: Kion Accounts API
  slug: kion-accounts-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage Kion application configuration settings
  name: Kion App Configuration API
  slug: kion-app-configuration-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage Azure ARM templates
  name: Kion Azure ARM Templates API
  slug: kion-azure-arm-templates-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage Azure policies
  name: Kion Azure Policies API
  slug: kion-azure-policies-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage Azure roles
  name: Kion Azure Roles API
  slug: kion-azure-roles-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage cloud access roles for OU and project level access
  name: Kion Cloud Access Roles API
  slug: kion-cloud-access-roles-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage cloud rules that enforce policies on cloud accounts
  name: Kion Cloud Rules API
  slug: kion-cloud-rules-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage AWS CloudFormation templates
  name: Kion CloudFormation Templates API
  slug: kion-cloudformation-templates-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage compliance checks for auditing cloud resources
  name: Kion Compliance Checks API
  slug: kion-compliance-checks-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage compliance standards grouping multiple compliance checks
  name: Kion Compliance Standards API
  slug: kion-compliance-standards-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage custom variables and overrides
  name: Kion Custom Variables API
  slug: kion-custom-variables-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage project enforcements
  name: Kion Enforcements API
  slug: kion-enforcements-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage funding sources for tracking and allocating cloud spend
  name: Kion Funding Sources API
  slug: kion-funding-sources-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage GCP IAM roles
  name: Kion GCP IAM Roles API
  slug: kion-gcp-iam-roles-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage AWS IAM policies
  name: Kion IAM Policies API
  slug: kion-iam-policies-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage identity management systems (IDMS)
  name: Kion Identity Management API
  slug: kion-identity-management-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage labels for organizing and categorizing resources
  name: Kion Labels API
  slug: kion-labels-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage organizational units (OUs) for hierarchical organization
  name: Kion Organizational Units API
  slug: kion-organizational-units-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage permission mappings at global, OU, project, and funding source levels
  name: Kion Permission Mappings API
  slug: kion-permission-mappings-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage projects which are the organizational unit for attaching cloud accounts
  name: Kion Projects API
  slug: kion-projects-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage SAML group associations for SSO integration
  name: Kion SAML Group Associations API
  slug: kion-saml-group-associations-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage AWS service control policies
  name: Kion Service Control Policies API
  slug: kion-service-control-policies-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage user groups for role-based access control
  name: Kion User Groups API
  slug: kion-user-groups-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage users within the Kion platform
  name: Kion Users API
  slug: kion-users-api
- baseURL: https://{kion-instance}/api/v3
  baseurl_source: declared
  description: Manage webhooks for event notifications
  name: Kion Webhooks API
  slug: kion-webhooks-api
artifact_total: 76
collections:
- collection_type: open
  name: Kion Cloud Operations Accounts API
  slug: open-kion-accounts-api
- collection_type: open
  name: Kion Cloud Operations Accounts App Configuration API
  slug: open-kion-app-configuration-api
- collection_type: open
  name: Kion Cloud Operations Accounts Azure ARM Templates API
  slug: open-kion-azure-arm-templates-api
- collection_type: open
  name: Kion Cloud Operations Accounts Azure Policies API
  slug: open-kion-azure-policies-api
- collection_type: open
  name: Kion Cloud Operations Accounts Azure Roles API
  slug: open-kion-azure-roles-api
- collection_type: open
  name: Kion Cloud Operations Accounts Cloud Access Roles API
  slug: open-kion-cloud-access-roles-api
- collection_type: open
  name: Kion Cloud Operations API
  slug: open-kion-cloud-operations-api
- collection_type: open
  name: Kion Cloud Operations Accounts Cloud Rules API
  slug: open-kion-cloud-rules-api
- collection_type: open
  name: Kion Cloud Operations Accounts CloudFormation Templates API
  slug: open-kion-cloudformation-templates-api
- collection_type: open
  name: Kion Cloud Operations Accounts Compliance Checks API
  slug: open-kion-compliance-checks-api
- collection_type: open
  name: Kion Cloud Operations Accounts Compliance Standards API
  slug: open-kion-compliance-standards-api
- collection_type: open
  name: Kion Cloud Operations Accounts Custom Variables API
  slug: open-kion-custom-variables-api
- collection_type: open
  name: Kion Cloud Operations Accounts Enforcements API
  slug: open-kion-enforcements-api
- collection_type: open
  name: Kion Cloud Operations Accounts Funding Sources API
  slug: open-kion-funding-sources-api
- collection_type: open
  name: Kion Cloud Operations Accounts GCP IAM Roles API
  slug: open-kion-gcp-iam-roles-api
- collection_type: open
  name: Kion Cloud Operations Accounts IAM Policies API
  slug: open-kion-iam-policies-api
- collection_type: open
  name: Kion Cloud Operations Accounts Identity Management API
  slug: open-kion-identity-management-api
- collection_type: open
  name: Kion Cloud Operations Accounts Labels API
  slug: open-kion-labels-api
- collection_type: open
  name: Kion Cloud Operations Accounts Organizational Units API
  slug: open-kion-organizational-units-api
- collection_type: open
  name: Kion Cloud Operations Accounts Permission Mappings API
  slug: open-kion-permission-mappings-api
- collection_type: open
  name: Kion Cloud Operations Accounts Projects API
  slug: open-kion-projects-api
- collection_type: open
  name: Kion Cloud Operations Accounts SAML Group Associations API
  slug: open-kion-saml-group-associations-api
- collection_type: open
  name: Kion Cloud Operations Accounts Service Control Policies API
  slug: open-kion-service-control-policies-api
- collection_type: open
  name: Kion Cloud Operations Accounts User Groups API
  slug: open-kion-user-groups-api
- collection_type: open
  name: Kion Cloud Operations Accounts Users API
  slug: open-kion-users-api
- collection_type: open
  name: Kion Cloud Operations Accounts Webhooks API
  slug: open-kion-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/kion/plans/kion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kion/rate-limits/kion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kion/finops/kion-finops.yml
  title: ''
  type: FinOps
  url: finops/kion-finops.yml
- group: other
  href: https://artifacts.apis.io/kion/capabilities/kion-capability-edges.yml
  title: Kion Business Capability Map
  type: CapabilityMap
  url: capabilities/kion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kion/agentic-access/kion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kion/security/kion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kion/security/kion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kion/authentication/kion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kion-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kiongroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kionsoftware
- group: company
  title: Kion – FinOps automated governance, self-hosted in AWS, Azure, GCP, and OCI.
  type: Website
  url: https://kion.io/
- group: company
  title: Blog – Kion
  type: Blog
  url: https://kion.io/blog/?Type=blog
- group: other
  title: Case Studies – Kion
  type: CaseStudies
  url: https://kion.io/resources/case-studies/?Type=case-study
- group: other
  title: The Glossary | Kion – Kion
  type: Glossary
  url: https://kion.io/resources/glossary/
- group: operate
  title: Support – Kion
  type: Support
  url: https://kion.io/resources/support/
- group: company
  title: Kion | Partners – Kion
  type: Partners
  url: https://kion.io/partners/providers/
- group: commercial
  title: Pricing and Licensing | Kion – Kion
  type: Pricing
  url: https://kion.io/why-kion/pricing-and-licensing/
- group: start
  title: Request Demo of Cloud Operations Software | Kion – Kion
  type: RequestDemo
  url: https://kion.io/platform/request-a-demo/
created: '2026-01-02'
description: Kion is a cloud operations platform that provides automated governance and FinOps capabilities across AWS, Azure, GCP, and OCI through a self-hosted deployment model. The platform consolidates multiple point solutions into a comprehensive system that helps organizations allocate and track cloud spending, identify savings opportunities, enforce budgets, and access real-time and forecasted financial data.
finops:
- has_sources: false
  method: generated
  name: Kion Finops
  primary_unit: request
  service_category: API
  slug: kion-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kion.png
json_schemas:
- name: Kion Account
  property_count: 14
  slug: account
- name: Kion AWS IAM Policy
  property_count: 10
  slug: aws-iam-policy
- name: Kion Cloud Access Role
  property_count: 14
  slug: cloud-access-role
- name: Kion Cloud Rule
  property_count: 20
  slug: cloud-rule
- name: Kion CloudFormation Template
  property_count: 12
  slug: cloudformation-template
- name: Kion Compliance Check
  property_count: 16
  slug: compliance-check
- name: Kion Compliance Standard
  property_count: 8
  slug: compliance-standard
- name: Kion Custom Variable
  property_count: 6
  slug: custom-variable
- name: Kion Funding Source
  property_count: 11
  slug: funding-source
- name: Kion Label
  property_count: 5
  slug: label
- name: Kion Organizational Unit
  property_count: 7
  slug: ou
- name: Kion Project
  property_count: 12
  slug: project
- name: Kion Service Control Policy
  property_count: 8
  slug: service-control-policy
- name: Kion User Group
  property_count: 7
  slug: user-group
- name: Kion User
  property_count: 8
  slug: user
- name: Kion Webhook
  property_count: 10
  slug: webhook
jsonld:
- class_count: 0
  name: Kion Context
  property_count: 16
  slug: kion-context
layout: provider
modified: '2026-05-19'
name: Kion
nav: Providers
network: true
overview: 'Kion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, App Configuration API, Azure ARM Templates API, and 22 more. Tagged areas include Cloud Operations, Compliance, Costs, FinOps, and Governance.


  The Kion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kion''s developer surface includes authentication, engineering blog, support, pricing, and 14 more developer resources.'
plans:
- name: Kion Plans Pricing
  plan_count: 3
  slug: kion-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Kion Rate Limits
  slug: kion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kion — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kion-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.3
    catalog_earned_first_party: 0.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 66.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kion/kion-2026-06-20T184046.png
security:
- kind: authentication
  name: Kion Authentication
  slug: kion-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kion Domain Security
  slug: kion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kion Trust Center
  slug: kion-trust-center
  summary_line: SOC 2, CSA STAR
slug: kion
tags:
- Cloud Operations
- Compliance
- Costs
- FinOps
- Governance
- Spend
website: https://kion.io/
---
