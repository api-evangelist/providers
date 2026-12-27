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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: BeyondTrust Agentic Access
  operation_count: 14
  slug: beyondtrust-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 6
apis:
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: API authentication and authorization
  name: BeyondTrust Authentication API
  slug: beyondtrust-authentication-api
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: Manage privileged account credentials and passwords
  name: BeyondTrust Credentials API
  slug: beyondtrust-credentials-api
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: Manage privileged accounts and their configurations
  name: BeyondTrust Managed Accounts API
  slug: beyondtrust-managed-accounts-api
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: Manage systems registered in Password Safe
  name: BeyondTrust Managed Systems API
  slug: beyondtrust-managed-systems-api
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: Submit and manage access requests for privileged accounts
  name: BeyondTrust Requests API
  slug: beyondtrust-requests-api
- baseURL: https://{host}/BeyondTrust/api/public/v3
  baseurl_source: declared
  description: Manage secrets and secret store entries
  name: BeyondTrust Secrets API
  slug: beyondtrust-secrets-api
artifact_total: 79
asyncapis:
- description: ''
  name: Beyondtrust Webhooks
  slug: beyondtrust-webhooks
collections:
- collection_type: open
  name: BeyondTrust Password Safe Authentication API
  slug: open-beyondtrust-authentication-api
- collection_type: open
  name: BeyondTrust Password Safe Authentication Credentials API
  slug: open-beyondtrust-credentials-api
- collection_type: open
  name: BeyondTrust Password Safe Authentication Managed Accounts API
  slug: open-beyondtrust-managed-accounts-api
- collection_type: open
  name: BeyondTrust Password Safe Authentication Managed Systems API
  slug: open-beyondtrust-managed-systems-api
- collection_type: open
  name: BeyondTrust Password Safe Authentication Requests API
  slug: open-beyondtrust-requests-api
- collection_type: open
  name: BeyondTrust Password Safe Authentication Secrets API
  slug: open-beyondtrust-secrets-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.beyondtrust.com/blog
- group: auth
  href: https://artifacts.apis.io/beyondtrust/well-known/beyondtrust-beyondtrust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beyondtrust-beyondtrust-security.txt
- group: commercial
  href: https://artifacts.apis.io/beyondtrust/finops/beyondtrust-finops.yml
  title: ''
  type: FinOps
  url: finops/beyondtrust-finops.yml
- group: operate
  href: https://artifacts.apis.io/beyondtrust/rate-limits/beyondtrust-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beyondtrust-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beyondtrust/plans/beyondtrust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beyondtrust-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/rules/beyondtrust-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/beyondtrust-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/rules/beyondtrust-rules.yml
  title: ''
  type: Spectral
  url: rules/beyondtrust-rules.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/rules/beyondtrust-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/beyondtrust-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/json-ld/beyondtrust-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beyondtrust-context.jsonld
- group: design
  href: https://artifacts.apis.io/beyondtrust/vocabulary/beyondtrust-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beyondtrust-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beyondtrust/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/asyncapi/beyondtrust-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beyondtrust-webhooks.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/data-model/beyondtrust-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyondtrust-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.beyondtrust.com/disclosure
- group: design
  href: https://artifacts.apis.io/beyondtrust/errors/beyondtrust-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyondtrust-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beyondtrust/conformance/beyondtrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyondtrust-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beyondtrust/well-known/beyondtrust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beyondtrust-security.txt
- group: agent
  href: https://artifacts.apis.io/beyondtrust/well-known/beyondtrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beyondtrust-well-known.yml
- group: other
  href: https://artifacts.apis.io/beyondtrust/hosts/beyondtrust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyondtrust-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyondtrust/vendors/beyondtrust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyondtrust-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://beyondtrust.com
- group: agent
  href: https://artifacts.apis.io/beyondtrust/agentic-access/beyondtrust-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beyondtrust-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beyondtrust/security/beyondtrust-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beyondtrust-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beyondtrust/security/beyondtrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyondtrust-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beyondtrust/authentication/beyondtrust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyondtrust-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beyondtrust
- group: start
  title: ''
  type: Portal
  url: https://docs.beyondtrust.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.beyondtrust.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BeyondTrust
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/beyondtrust/refs/heads/main/rules/beyondtrust-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/beyondtrust/refs/heads/main/vocabulary/beyondtrust-vocabulary.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/beyondtrust/pwning-agentcore-code-interpreter
created: '2025-02-17'
description: BeyondTrust is a cybersecurity company specializing in privileged access management (PAM) and vulnerability management solutions. Their products help organizations prevent data breaches, malware attacks, and insider threats by identifying and controlling the access of privileged users, accounts, and credentials across the enterprise.
examples:
- key_count: 5
  name: BeyondTrust Create Request Body Example
  slug: beyondtrust-create-request-body-example
- key_count: 6
  name: BeyondTrust Create Secret Request Example
  slug: beyondtrust-create-secret-request-example
- key_count: 2
  name: BeyondTrust Credential Response Example
  slug: beyondtrust-credential-response-example
- key_count: 8
  name: BeyondTrust Managed Account Example
  slug: beyondtrust-managed-account-example
- key_count: 6
  name: BeyondTrust Managed System Example
  slug: beyondtrust-managed-system-example
- key_count: 11
  name: BeyondTrust Request Example
  slug: beyondtrust-request-example
- key_count: 7
  name: BeyondTrust Secret Example
  slug: beyondtrust-secret-example
- key_count: 7
  name: BeyondTrust Secret With Value Example
  slug: beyondtrust-secret-with-value-example
- key_count: 4
  name: BeyondTrust Session Response Example
  slug: beyondtrust-session-response-example
- key_count: 2
  name: BeyondTrust Sign App In Request Example
  slug: beyondtrust-sign-app-in-request-example
- key_count: 2
  name: BeyondTrust Update Request Body Example
  slug: beyondtrust-update-request-body-example
features:
- description: Automatically discover, manage, and rotate passwords for privileged accounts across systems.
  name: Privileged Password Management
- description: Grant time-limited, approval-based access to privileged accounts minimizing standing privileges.
  name: Just-In-Time Privileged Access
- description: Store, manage, and retrieve application secrets, API keys, and credentials securely.
  name: Secrets Safe
- description: Record, monitor, and control privileged remote sessions for audit and compliance.
  name: Session Management
- description: Remove admin rights from endpoints while allowing approved applications to run.
  name: Endpoint Privilege Management
- description: Provide secure remote access to privileged systems without VPN or exposed credentials.
  name: Privileged Remote Access
- description: Identify and prioritize vulnerabilities across the attack surface.
  name: Vulnerability Management
- description: Extend Active Directory authentication and group policies to Unix and Linux systems.
  name: AD Bridge
finops:
- has_sources: false
  method: generated
  name: BeyondTrust Finops
  primary_unit: request
  service_category: API
  slug: beyondtrust-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beyondtrust.png
integrations:
- description: Integrate access requests with ServiceNow ITSM workflows for approval management.
  name: ServiceNow
- description: Sync users, groups, and managed accounts from Active Directory.
  name: Active Directory
- description: Manage privileged access to AWS IAM roles and EC2 instances.
  name: AWS
- description: Integrate with Azure Active Directory and manage Azure privileged identities.
  name: Azure
- description: Bridge BeyondTrust and HashiCorp Vault for secrets management.
  name: HashiCorp Vault
- description: Forward audit logs and session recordings to Splunk for SIEM analysis.
  name: Splunk
- description: Manage BeyondTrust Password Safe resources as infrastructure as code.
  name: Terraform
json_schemas:
- name: CreateRequestBody
  property_count: 5
  slug: beyondtrust-create-request-body
- name: CreateSecretRequest
  property_count: 6
  slug: beyondtrust-create-secret-request
- name: CredentialResponse
  property_count: 2
  slug: beyondtrust-credential-response
- name: ManagedAccount
  property_count: 8
  slug: beyondtrust-managed-account
- name: ManagedSystem
  property_count: 6
  slug: beyondtrust-managed-system
- name: Request
  property_count: 11
  slug: beyondtrust-request
- name: Secret
  property_count: 7
  slug: beyondtrust-secret
- name: SecretWithValue
  property_count: 7
  slug: beyondtrust-secret-with-value
- name: SessionResponse
  property_count: 4
  slug: beyondtrust-session-response
- name: SignAppInRequest
  property_count: 2
  slug: beyondtrust-sign-app-in-request
- name: UpdateRequestBody
  property_count: 2
  slug: beyondtrust-update-request-body
json_structures:
- name: BeyondTrust Create Request Body Structure
  property_count: 5
  slug: beyondtrust-create-request-body-structure
- name: BeyondTrust Create Secret Request Structure
  property_count: 6
  slug: beyondtrust-create-secret-request-structure
- name: BeyondTrust Credential Response Structure
  property_count: 2
  slug: beyondtrust-credential-response-structure
- name: BeyondTrust Managed Account Structure
  property_count: 8
  slug: beyondtrust-managed-account-structure
- name: BeyondTrust Managed System Structure
  property_count: 6
  slug: beyondtrust-managed-system-structure
- name: BeyondTrust Request Structure
  property_count: 11
  slug: beyondtrust-request-structure
- name: BeyondTrust Secret Structure
  property_count: 7
  slug: beyondtrust-secret-structure
- name: BeyondTrust Secret With Value Structure
  property_count: 7
  slug: beyondtrust-secret-with-value-structure
- name: BeyondTrust Session Response Structure
  property_count: 4
  slug: beyondtrust-session-response-structure
- name: BeyondTrust Sign App In Request Structure
  property_count: 2
  slug: beyondtrust-sign-app-in-request-structure
- name: BeyondTrust Update Request Body Structure
  property_count: 2
  slug: beyondtrust-update-request-body-structure
jsonld:
- class_count: 13
  name: Beyondtrust Context
  property_count: 37
  slug: beyondtrust-context
layout: provider
modified: '2026-10-06'
name: BeyondTrust
nav: Providers
network: true
overview: 'BeyondTrust is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Credentials API, Managed Accounts API, and 3 more. Tagged areas include Access, Identity and Access Management, Compliance, Credentials, and Privileged Access Management.


  The BeyondTrust catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  BeyondTrust''s developer surface includes engineering blog, authentication, developer portal, getting-started guide, and 28 more developer resources.'
plans:
- name: BeyondTrust Plans Pricing
  plan_count: 3
  slug: beyondtrust-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: BeyondTrust Rate Limits
  slug: beyondtrust-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BeyondTrust — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: beyondtrust-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: BeyondTrust API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: beyondtrust-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: BeyondTrust API Rules
  rule_count: 29
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 14
  slug: beyondtrust-spectral-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.58
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.5
    catalog_earned_first_party: 0.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 39.1
    developer_ergonomics: 45.9
    discoverability: 89.3
    operational_transparency: 28.6
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beyondtrust/beyondtrust-2026-06-20T173216.png
security:
- kind: authentication
  name: BeyondTrust Authentication
  slug: beyondtrust-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BeyondTrust Domain Security
  slug: beyondtrust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BeyondTrust Vulnerability Disclosure
  slug: beyondtrust-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: beyondtrust-authentication-sign-in-out
  slug: beyondtrust-authentication-sign-in-out
  url: https://artifacts.apis.io/beyondtrust/skills/beyondtrust-authentication-sign-in-out.md
slug: beyondtrust
tags:
- Access
- Identity and Access Management
- Compliance
- Credentials
- Privileged Access Management
- Security
- Secrets
- Zero Trust
use_cases:
- description: Eliminate persistent privileged access by granting just-in-time credentials on demand.
  name: Zero Standing Privileges
- description: Retrieve credentials and secrets programmatically in CI/CD pipelines without hardcoded credentials.
  name: DevOps Secrets Management
- description: Automatically discover and on-board all privileged accounts across hybrid environments.
  name: Privileged Account Discovery
- description: Generate audit trails for all privileged access to meet SOX, PCI-DSS, and HIPAA requirements.
  name: Compliance Reporting
- description: Prevent lateral movement by removing local admin rights and controlling privileged access.
  name: Ransomware Prevention
- description: Grant temporary, monitored access to vendors and contractors without sharing credentials.
  name: Third-Party Vendor Access
website: https://beyondtrust.com
---
