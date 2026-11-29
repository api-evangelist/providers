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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 175
  human_in_the_loop: 10
  name: Fortanix Agentic Access
  operation_count: 316
  slug: fortanix-agentic-access
  summary_line: 316 operations · 175 acting · 10 human-in-the-loop
api_count: 3
apis:
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: 'REST API for the Fortanix Confidential Computing Manager (CCM) backend: compute-node and application enrollment, enclave image build and conversion, attestation, certificate issuance, container regist'
  name: Fortanix Confidential Computing Manager REST API
  slug: ccm
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Account_extensions API from Fortanix — 1 operation(s) for account_extensions.
  name: Fortanix Account Extensions API
  slug: fortanix-account-extensions-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Accounts API from Fortanix — 9 operation(s) for accounts.
  name: Fortanix Accounts API
  slug: fortanix-accounts-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Admin API from Fortanix — 1 operation(s) for admin.
  name: Fortanix Admin API
  slug: fortanix-admin-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The App API from Fortanix — 5 operation(s) for app.
  name: Fortanix App API
  slug: fortanix-app-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The ApplicationConfig API from Fortanix — 4 operation(s) for applicationconfig.
  name: Fortanix Application Config API
  slug: fortanix-applicationconfig-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Approval_requests API from Fortanix — 6 operation(s) for approval_requests.
  name: Fortanix Approval Requests API
  slug: fortanix-approval-requests-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Apps API from Fortanix — 7 operation(s) for apps.
  name: Fortanix Apps API
  slug: fortanix-apps-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Auth API from Fortanix — 5 operation(s) for auth.
  name: Fortanix Auth API
  slug: fortanix-auth-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding creating or ending a session.
  name: Fortanix Authentication API
  slug: fortanix-authentication-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Batch API from Fortanix — 1 operation(s) for batch.
  name: Fortanix Batch API
  slug: fortanix-batch-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Build API from Fortanix — 5 operation(s) for build.
  name: Fortanix Build API
  slug: fortanix-build-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Certificate API from Fortanix — 1 operation(s) for certificate.
  name: Fortanix Certificate API
  slug: fortanix-certificate-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Credentials API from Fortanix — 3 operation(s) for credentials.
  name: Fortanix Credentials API
  slug: fortanix-credentials-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Crypto API from Fortanix — 24 operation(s) for crypto.
  name: Fortanix Crypto API
  slug: fortanix-crypto-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Dataset API from Fortanix — 2 operation(s) for dataset.
  name: Fortanix Dataset API
  slug: fortanix-dataset-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to AWS.
  name: Fortanix Discovery Aws Reports API
  slug: fortanix-discoveryawsreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to Azure.
  name: Fortanix Discovery Azure Reports API
  slug: fortanix-discoveryazurereports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the connection.
  name: Fortanix Discovery Connection API
  slug: fortanix-discoveryconnection-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to DSM.
  name: Fortanix Discovery Dsm Reports API
  slug: fortanix-discoverydsmreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the details about the inventory objects.
  name: Fortanix Discovery Inventory API
  slug: fortanix-discoveryinventory-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to On-Prem infrastructure.
  name: Fortanix Discovery On Prem Reports API
  slug: fortanix-discoveryonpremreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the policies.
  name: Fortanix Discovery Policies API
  slug: fortanix-discoverypolicies-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the PQC reports.
  name: Fortanix Discovery Pqc Reports API
  slug: fortanix-discoverypqcreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the scans.
  name: Fortanix Discovery Scan API
  slug: fortanix-discoveryscan-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the details about the inventory objects associated to a scan.
  name: Fortanix Discovery Scan Inventory API
  slug: fortanix-discoveryscaninventory-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports for Services.
  name: Fortanix Discovery Services Reports API
  slug: fortanix-discoveryservicesreports-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The External_roles API from Fortanix — 3 operation(s) for external_roles.
  name: Fortanix External Roles API
  slug: fortanix-external-roles-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Fido API from Fortanix — 2 operation(s) for fido.
  name: Fortanix Fido API
  slug: fortanix-fido-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Groups API from Fortanix — 10 operation(s) for groups.
  name: Fortanix Groups API
  slug: fortanix-groups-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Keys API from Fortanix — 20 operation(s) for keys.
  name: Fortanix Keys API
  slug: fortanix-keys-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Logs API from Fortanix — 1 operation(s) for logs.
  name: Fortanix Logs API
  slug: fortanix-logs-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Marketplace API from Fortanix — 1 operation(s) for marketplace.
  name: Fortanix Marketplace API
  slug: fortanix-marketplace-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  conformant_ops: 2
  description: The Misc API from Fortanix — 9 operation(s) for misc.
  name: Fortanix Misc API
  slug: fortanix-misc-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Node API from Fortanix — 5 operation(s) for node.
  name: Fortanix Node API
  slug: fortanix-node-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Plugins API from Fortanix — 2 operation(s) for plugins.
  name: Fortanix Plugins API
  slug: fortanix-plugins-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Registry API from Fortanix — 4 operation(s) for registry.
  name: Fortanix Registry API
  slug: fortanix-registry-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Roles API from Fortanix — 2 operation(s) for roles.
  name: Fortanix Roles API
  slug: fortanix-roles-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Session API from Fortanix — 11 operation(s) for session.
  name: Fortanix Session API
  slug: fortanix-session-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Stats API from Fortanix — 5 operation(s) for stats.
  name: Fortanix Stats API
  slug: fortanix-stats-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from Fortanix — 1 operation(s) for system.
  name: Fortanix System API
  slug: fortanix-system-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Task API from Fortanix — 3 operation(s) for task.
  name: Fortanix Task API
  slug: fortanix-task-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Tools API from Fortanix — 2 operation(s) for tools.
  name: Fortanix Tools API
  slug: fortanix-tools-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Users API from Fortanix — 20 operation(s) for users.
  name: Fortanix Users API
  slug: fortanix-users-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Version API from Fortanix — 1 operation(s) for version.
  name: Fortanix Version API
  slug: fortanix-version-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Workflow API from Fortanix — 2 operation(s) for workflow.
  name: Fortanix Workflow API
  slug: fortanix-workflow-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The WorkflowFinal API from Fortanix — 3 operation(s) for workflowfinal.
  name: Fortanix Workflow Final API
  slug: fortanix-workflowfinal-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Zone API from Fortanix — 5 operation(s) for zone.
  name: Fortanix Zone API
  slug: fortanix-zone-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Compute Clusters API from Fortanix — 2 operation(s) for compute clusters.
  name: Fortanix Compute Clusters API
  slug: fortanix-compute-clusters-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Workflow Runs API from Fortanix — 5 operation(s) for workflow runs.
  name: Fortanix Workflow Runs API
  slug: fortanix-workflow-runs-api
artifact_total: 66
collections:
- collection_type: open
  name: Armor API
  slug: open-fortanix-armor-key-insight-openapi-original
- collection_type: open
  name: Confidential Computing Manager
  slug: open-fortanix-ccm-openapi-original
- collection_type: open
  name: Fortanix DSM REST API
  slug: open-fortanix-dsm-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/fortanix/capabilities/fortanix-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fortanix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fortanix/overlays/fortanix-dsm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fortanix-dsm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fortanix/overlays/fortanix-armor-key-insight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fortanix-armor-key-insight-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fortanix/mcp/fortanix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fortanix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/agentic-access/fortanix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortanix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fortanix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortanix-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortanix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.fortanix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.fortanix.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://support.fortanix.com/apidocs/dsm-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://support.fortanix.com/docs/getting-started-with-fortanix-dsm
- group: operate
  title: ''
  type: Support
  url: https://support.fortanix.com/docs/fortanix-support
- group: company
  title: ''
  type: Blog
  url: https://www.fortanix.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortanix
- group: start
  title: ''
  type: SignUp
  url: https://www.fortanix.com/start-your-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortanix.com/legal/agreements-and-standard-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortanix.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortanix.com/
- group: start
  title: ''
  type: Console
  url: https://amer.smartkey.io/
- group: auth
  href: https://artifacts.apis.io/fortanix/authentication/fortanix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortanix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/scopes/fortanix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fortanix-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortanix-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fortanix.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.fortanix.com/trust-center
- group: auth
  href: https://artifacts.apis.io/fortanix/well-known/fortanix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortanix-security.txt
- group: agent
  href: https://artifacts.apis.io/fortanix/well-known/fortanix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortanix-well-known.yml
- group: build
  href: https://artifacts.apis.io/fortanix/packages/fortanix-packages.yml
  title: ''
  type: Packages
  url: packages/fortanix-packages.yml
- group: build
  href: https://artifacts.apis.io/fortanix/packages/fortanix-packages.yml
  title: ''
  type: SDKs
  url: packages/fortanix-packages.yml
- group: build
  href: https://artifacts.apis.io/fortanix/cli/fortanix-cli.yml
  title: ''
  type: CLI
  url: cli/fortanix-cli.yml
- group: start
  href: https://artifacts.apis.io/fortanix/sandbox/fortanix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fortanix-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fortanix/lifecycle/fortanix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fortanix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fortanix/changelog/fortanix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fortanix-changelog.yml
- group: design
  href: https://artifacts.apis.io/fortanix/conventions/fortanix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fortanix-conventions.yml
- group: design
  href: https://artifacts.apis.io/fortanix/conformance/fortanix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortanix-conformance.yml
- group: design
  href: https://artifacts.apis.io/fortanix/errors/fortanix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortanix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fortanix/data-model/fortanix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortanix-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/llms/fortanix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortanix-llms.txt
created: '2026-08-01'
description: Fortanix is a data-security company building the Fortanix Data & AI Security Platform, a unified control plane for enterprise cryptography. Its products include Data Security Manager (DSM) — a FIPS 140-2 Level 3 validated key-management, HSM, tokenization and secrets service delivered as SaaS or as on-premises appliances; Confidential Computing Manager (CCM) for enclave conversion, attestation and workload signing on Intel SGX and AWS Nitro; Key Insight for cryptographic discovery, posture and post-quantum readiness across cloud and on-premises estates; and Fortanix Armor. All three products publish public REST APIs with machine-readable OpenAPI/Swagger contracts, and Fortanix ships first-party client SDKs (Java, Python, Go, Rust, C#, PHP, JavaScript), a Python CLI (sdkms-cli), Terraform providers, and legacy cryptographic interfaces (PKCS#11, Microsoft CNG, Java JCE).
image: https://cdn.aglty.io/fortanix/global-header/fortanix-logo.svg
layout: provider
modified: '2026-08-01'
name: Fortanix
nav: Providers
network: true
overview: 'Fortanix publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Confidential Computing Manager REST API, Account Extensions API, Accounts API, and 47 more. Tagged areas include Company, Security, Encryption, Key Management, and Cryptography.


  The Fortanix catalog on APIs.io includes 1 Spectral governance ruleset.


  Fortanix''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, developer console, and 32 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fortanix API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 11
  slug: fortanix-rules
scopes:
- name: Fortanix Scopes
  scope_count: 0
  slug: fortanix-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 15.1
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 80.4
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortanix/fortanix-2026-08-07T165417.png
security:
- kind: authentication
  name: Fortanix Authentication
  slug: fortanix-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Fortanix Domain Security
  slug: fortanix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fortanix Vulnerability Disclosure
  slug: fortanix-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Fortanix Trust Center
  slug: fortanix-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FIPS 140-2 Level 3, CIS Benchmarks
skill_count: 6
skills:
- name: Authenticate a Fortanix DSM session
  slug: fortanix-authenticate-session
- name: Create a key and encrypt data with Fortanix DSM
  slug: fortanix-create-key-and-encrypt
- name: Read Fortanix Key Insight discovery scans and PQC reports
  slug: fortanix-key-insight-discovery-scan
- name: Provision a Fortanix DSM application identity
  slug: fortanix-provision-application-identity
- name: Run a Fortanix DSM quorum approval workflow
  slug: fortanix-quorum-approval-workflow
- name: Rotate and retire a Fortanix DSM key
  slug: fortanix-rotate-and-retire-key
slug: fortanix
tags:
- Company
- Security
- Encryption
- Key Management
- Cryptography
- Confidential Computing
- HSM
- Data Security
- Post-Quantum
- Secrets Management
website: https://www.fortanix.com/
---
