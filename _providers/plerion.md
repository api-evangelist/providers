---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: The Plerion Risk Score (PRS) Engine has calculated Alerts that are the highest priority items based on the available information across Identity, Configuration, and Vulnerability Management. Alerts of
  name: Plerion Alerts API
  phrasing_intents:
  - id: listTenantAlerts
    intent: List tenant alerts
    question: Which alerts are raised for my tenant?
  phrasing_ops: 1
  slug: plerion-alerts-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: Asset Group is classifying assets into specific group based on the different criteria such as integration, asset tag, resource type and resource name. This helps users to manage, organize, and analyze
  name: Plerion Asset groups API
  phrasing_intents:
  - id: listTenantAssetGroups
    intent: List asset groups
    question: Which asset groups exist in my tenant?
  - id: createAssetGroups
    intent: Create an asset group
    question: How do I group assets together with rules?
  - id: getSingleAssetGroup
    intent: Get an asset group
    question: What rules does a particular asset group use?
  - id: updateAssetGroups
    intent: Update an asset group
    question: Can I change the rules of an existing asset group?
  - id: deleteAssetGroups
    intent: Delete an asset group
    question: How do I remove an asset group I no longer use?
  phrasing_ops: 5
  slug: plerion-asset-groups-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: Plerion Assets form the basis upon which all Plerion contextual security is reported. Every unique cloud resource on which Plerion collects information is classified as a single asset on the Plerion p
  name: Plerion Assets API
  phrasing_intents:
  - id: listTenantAssets
    intent: List a tenant's assets
    question: Which assets does Plerion see across my tenant?
  - id: getTenantAsset
    intent: Get a tenant asset
    question: What are the details of one asset in my tenant?
  - id: getAssetSbom
    intent: Get an asset's SBOM
    question: Where do I download the Software Bill of Materials for an asset?
  phrasing_ops: 3
  slug: plerion-assets-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: 'Audit logs provide a comprehensive trail of user activities and system operations within a tenant. These logs capture important events such as user logins, API calls, configuration changes, and other '
  name: Plerion Audit logs API
  phrasing_intents:
  - id: listTenantAuditLogs
    intent: List tenant audit trail entries
    question: Who logged in to my tenant last week?
  phrasing_ops: 1
  slug: plerion-audit-logs-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: In order to connect your AWS account to Plerion or update existing account, you will need, <ol> <li> <b>CloudFormation Template URL</b>. Retrieve the template from <a href="#tag/AWS-Integration/operat
  name: Plerion AWS integration API
  phrasing_intents:
  - id: getExternalId
    intent: Get the tenant's external ID
    question: What external ID does Plerion use for cross-account access to my AWS role?
  - id: createTemporaryToken
    intent: Generate a temporary token for AWS integration
    question: How do I get a temporary token to create an AWS integration?
  - id: getCloudformationTemplate
    intent: Get the CloudFormation template for AWS integration
    question: Where do I get the CloudFormation template to create an AWS integration?
  phrasing_ops: 3
  slug: plerion-aws-integration-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: The Code security API from Plerion — 4 operation(s) for code security.
  name: Plerion Code security API
  phrasing_intents:
  - id: postIaCScan
    intent: Upload IaC for security scanning
    question: How do I scan my Terraform or CloudFormation files for security issues?
  - id: listIaCScansByTenant
    intent: List IaC scans
    question: Which infrastructure-as-code scans have run for my tenant?
  - id: getIaCFindingsByScanId
    intent: List findings from an IaC scan
    question: What security findings did a specific IaC scan produce?
  - id: getIaCVulnerabilitiesByScanId
    intent: List vulnerabilities found in an IaC scan
    question: Which known vulnerabilities were found in an IaC scan?
  phrasing_ops: 4
  slug: plerion-code-security-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: Compliance Frameworks help our customers meet their regulatory and compliance obligations, and reduce compliance risk, enabling them to achieve their strategic objectives. Plerion offers customers hun
  name: Plerion Compliance frameworks API
  phrasing_intents:
  - id: listTenantComplianceFrameworks
    intent: List compliance frameworks and posture
    question: Which compliance frameworks exist across my tenant and what is the overall compliance posture?
  - id: downloadComplianceFramework
    intent: Download a compliance report
    question: How do I download a compliance framework summary report for an integration?
  - id: requestComplianceFrameworkReport
    intent: Request a compliance framework report
    question: How do I generate a compliance report for an integration?
  phrasing_ops: 3
  slug: plerion-compliance-frameworks-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: Findings are the results of the Plerion Detection Engine (PDE) Detection reporting a finding and rating the severity of the finding as it relates to best practices or a relevant compliance standard. P
  name: Plerion Findings API
  phrasing_intents:
  - id: listTenantFindings
    intent: List findings across the tenant
    question: Which findings across my tenant are failing?
  phrasing_ops: 1
  slug: plerion-findings-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: Integrations enable customers to connect their own cloud environments to the Plerion platform. Integrations allow for the collection of data from the integrated environment, e.g. Connecting Plerion to
  name: Plerion Integrations API
  phrasing_intents:
  - id: listTenantIntegrations
    intent: List inbound integrations
    question: Which inbound integrations have I added across the tenant?
  phrasing_ops: 1
  slug: plerion-integrations-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: In a cloud environment there are usually many hundreds or thousands of misconfigurations, but which of those pose a clear and present danger of a breach? That’s what the Plerion risk is about.
  name: Plerion Risks API
  phrasing_intents:
  - id: listTenantRisks
    intent: List risks across the tenant
    question: What risks are open across my tenant?
  phrasing_ops: 1
  slug: plerion-risks-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: The Plerion platform caters for multi-tenancy. Multi-tenancy within the Plerion platform delivers isolation for the integrations supported by Plerion. Each Tenancy (Tenant) allows for multiple inbound
  name: Plerion Tenant API
  phrasing_intents:
  - id: getTenantDetails
    intent: Get my tenant's risk score and details
    question: What is my tenant's current risk score?
  - id: getTenantUsage
    intent: Get my tenant's unit usage
    question: How many Plerion units has my tenant consumed this period?
  phrasing_ops: 2
  slug: plerion-tenant-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: The Vulnerabilities API from Plerion — 3 operation(s) for vulnerabilities.
  name: Plerion Vulnerabilities API
  phrasing_intents:
  - id: listTenantVulnerabilities
    intent: List vulnerabilities across the tenant
    question: Which vulnerabilities does Plerion find across my tenant?
  - id: createVulnerabilityExemptionInProfile
    intent: Exempt a vulnerability in a profile
    question: How do I suppress a vulnerability in a profile for a business reason?
  - id: listVulnerabilityExemptionsInProfile
    intent: List a profile's vulnerability exemptions
    question: What vulnerability exemptions are defined in a given profile?
  - id: getVulnerabilityExemption
    intent: Get a vulnerability exemption
    question: What conditions does a specific vulnerability exemption cover?
  - id: deleteVulnerabilityExemption
    intent: Delete a vulnerability exemption
    question: How do I remove a vulnerability exemption from a profile?
  - id: updateVulnerabilityExemption
    intent: Update a vulnerability exemption
    question: Can I change the reason on an existing vulnerability exemption?
  phrasing_ops: 6
  slug: plerion-vulnerabilities-api
- baseURL: https://au.api.plerion.com
  baseurl_source: declared
  description: The AWS Well-Architected Framework helps customers design secure, high-performing, resilient, and efficient cloud infrastructure. Plerion continuously assesses your environment against the AWS Well-Ar
  name: Plerion Well-Architected frameworks API
  phrasing_intents:
  - id: listTenantWellArchitectedFrameworks
    intent: List Well-Architected frameworks
    question: Which AWS Well-Architected frameworks does my tenant have?
  - id: downloadWellArchitectedFramework
    intent: Get a Well-Architected report download URL
    question: How do I download a Well-Architected framework summary report for an integration?
  - id: requestWellArchitectedFrameworkReport
    intent: Request a Well-Architected report
    question: How do I generate a Well-Architected report for an integration?
  phrasing_ops: 3
  slug: plerion-well-architected-frameworks-api
artifact_total: 37
collections:
- collection_type: open
  name: Plerion API Documentation Alerts API
  slug: open-plerion-alerts-api
- collection_type: open
  name: Plerion API Documentation Alerts Asset groups API
  slug: open-plerion-asset-groups-api
- collection_type: open
  name: Plerion API Documentation Alerts Assets API
  slug: open-plerion-assets-api
- collection_type: open
  name: Plerion API Documentation Alerts Audit logs API
  slug: open-plerion-audit-logs-api
- collection_type: open
  name: Plerion API Documentation Alerts AWS integration API
  slug: open-plerion-aws-integration-api
- collection_type: open
  name: Plerion API Documentation Alerts Code security API
  slug: open-plerion-code-security-api
- collection_type: open
  name: Plerion API Documentation Alerts Compliance frameworks API
  slug: open-plerion-compliance-frameworks-api
- collection_type: open
  name: Plerion API Documentation Alerts Findings API
  slug: open-plerion-findings-api
- collection_type: open
  name: Plerion API Documentation Alerts Integrations API
  slug: open-plerion-integrations-api
- collection_type: open
  name: Plerion API Documentation Alerts Risks API
  slug: open-plerion-risks-api
- collection_type: open
  name: Plerion API Documentation Alerts Tenant API
  slug: open-plerion-tenant-api
- collection_type: open
  name: Plerion API Documentation Alerts Vulnerabilities API
  slug: open-plerion-vulnerabilities-api
- collection_type: open
  name: Plerion API Documentation Alerts Well-Architected frameworks API
  slug: open-plerion-well-architected-frameworks-api
common:
- group: commercial
  href: https://artifacts.apis.io/plerion/plans/plerion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plerion-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.plerion.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/plerion/capabilities/plerion-capability-edges.yml
  title: Plerion Business Capability Map
  type: CapabilityMap
  url: capabilities/plerion-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/plerion/overlays/plerion-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plerion-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://plerion.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.plerion.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plerion.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plerion.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plerion.com/api-reference/index
- group: auth
  href: https://artifacts.apis.io/plerion/authentication/plerion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plerion-authentication.yml
- group: build
  href: https://artifacts.apis.io/plerion/cli/plerion-cli.yml
  title: ''
  type: CLI
  url: cli/plerion-cli.yml
- group: build
  href: https://artifacts.apis.io/plerion/packages/plerion-packages.yml
  title: ''
  type: Packages
  url: packages/plerion-packages.yml
- group: agent
  href: https://artifacts.apis.io/plerion/mcp/plerion-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/plerion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plerion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/plerion/llms/plerion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plerion-llms.txt
- group: design
  href: https://artifacts.apis.io/plerion/conventions/plerion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plerion-conventions.yml
- group: design
  href: https://artifacts.apis.io/plerion/errors/plerion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plerion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plerion/lifecycle/plerion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plerion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plerion/conformance/plerion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plerion-conformance.yml
- group: design
  href: https://artifacts.apis.io/plerion/data-model/plerion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plerion-data-model.yml
- group: agent
  href: https://artifacts.apis.io/plerion/well-known/plerion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plerion-well-known.yml
- group: auth
  href: https://artifacts.apis.io/plerion/security/plerion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plerion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plerion/security/plerion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plerion-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.plerion.com/company/vulnerability-disclosure-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.plerion.com/
- group: operate
  href: https://artifacts.apis.io/plerion/changelog/plerion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plerion-changelog.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plerionhq
- group: company
  title: ''
  type: Blog
  url: https://www.plerion.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plerion.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.plerion.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.plerion.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plerion.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plerion.com/company/privacy-policy
- group: other
  href: https://artifacts.apis.io/plerion/privacy/plerion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plerion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plerion/compliance/plerion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plerion-compliance.yml
created: '2026-07-17'
description: Plerion is an AI-powered cloud security platform that gives teams unified visibility and automated remediation across cloud, code, and AI. It covers Cloud Security Posture Management (CSPM) for AWS, Azure, GCP, and Kubernetes; Cloud Workload Protection (CWPP) with vulnerability and SBOM scanning; Code Security (IaC and SCA scanning for GitHub, GitLab, and Bitbucket); AI Security Posture Management (AI-SPM) for Bedrock, OpenAI, and Anthropic deployments; attack-path analysis, entitlements analysis, resource access grants, and compliance tracking against frameworks like ISO 27001, SOC 2, CIS, and ISMS-P. Plerion exposes a tenant-scoped REST API (Bearer API key, regional hosts) plus a cross-platform CLI so teams can query findings, assets, risks, vulnerabilities, and compliance posture programmatically.
finops:
- has_sources: true
  method: derived
  name: Plerion Finops
  primary_unit: monthly cloud spend band
  service_category: ''
  slug: plerion-finops
  template: false
image: https://www.plerion.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Plerion
nav: Providers
network: true
overview: 'Plerion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Alerts API, Asset groups API, Assets API, and 10 more. Tagged areas include Company, Security, Cloud Security, CSPM, and Cloud Workload Protection.


  The Plerion catalog on APIs.io includes 1 Spectral governance ruleset.


  Plerion''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, engineering blog, and 28 more developer resources.'
plans:
- name: Plerion Plans Pricing
  plan_count: 1
  slug: plerion-plans-pricing
- name: Plerion Price Estimates
  plan_count: 0
  slug: plerion-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Plerion API Rules
  rule_count: 75
  severity_counts:
    error: 67
    hint: 0
    info: 2
    warn: 6
  slug: plerion-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.88
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 64.8
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 56.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plerion/plerion-2026-08-17T081306.png
security:
- kind: authentication
  name: Plerion Authentication
  slug: plerion-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Plerion Domain Security
  slug: plerion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plerion Vulnerability Disclosure
  slug: plerion-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Plerion Trust Center
  slug: plerion-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Pull a Plerion compliance framework report
  slug: plerion-compliance-report
  url: https://artifacts.apis.io/plerion/skills/plerion-compliance-report.md
- name: Scan Infrastructure-as-Code with Plerion
  slug: plerion-scan-iac
  url: https://artifacts.apis.io/plerion/skills/plerion-scan-iac.md
- name: Triage Plerion security findings
  slug: plerion-triage-findings
  url: https://artifacts.apis.io/plerion/skills/plerion-triage-findings.md
slug: plerion
tags:
- Company
- Security
- Cloud Security
- CSPM
- Cloud Workload Protection
- Vulnerability Management
- Compliance
- AI Security
- DevSecOps
website: https://plerion.com
---
