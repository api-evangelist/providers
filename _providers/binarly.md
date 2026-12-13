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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Binarly Agentic Access
  operation_count: 109
  slug: binarly-agentic-access
  summary_line: 109 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Assistant API from Binarly — 5 operation(s) for assistant.
  name: Binarly Assistant API
  slug: binarly-assistant-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Chart API from Binarly — 7 operation(s) for chart.
  name: Binarly Chart API
  slug: binarly-chart-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Escalation API from Binarly — 1 operation(s) for escalation.
  name: Binarly Escalation API
  slug: binarly-escalation-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The File API from Binarly — 4 operation(s) for file.
  name: Binarly File API
  slug: binarly-file-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Finding API from Binarly — 4 operation(s) for finding.
  name: Binarly Finding API
  slug: binarly-finding-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Grid API from Binarly — 12 operation(s) for grid.
  name: Binarly Grid API
  slug: binarly-grid-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Group API from Binarly — 5 operation(s) for group.
  name: Binarly Group API
  slug: binarly-group-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Image API from Binarly — 15 operation(s) for image.
  name: Binarly Image API
  slug: binarly-image-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Integration API from Binarly — 10 operation(s) for integration.
  name: Binarly Integration API
  slug: binarly-integration-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Notification API from Binarly — 1 operation(s) for notification.
  name: Binarly Notification API
  slug: binarly-notification-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Product API from Binarly — 4 operation(s) for product.
  name: Binarly Product API
  slug: binarly-product-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The RoleBinding API from Binarly — 3 operation(s) for rolebinding.
  name: Binarly RoleBinding API
  slug: binarly-rolebinding-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Scan API from Binarly — 5 operation(s) for scan.
  name: Binarly Scan API
  slug: binarly-scan-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Search API from Binarly — 2 operation(s) for search.
  name: Binarly Search API
  slug: binarly-search-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Subscription API from Binarly — 2 operation(s) for subscription.
  name: Binarly Subscription API
  slug: binarly-subscription-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The TempFile API from Binarly — 1 operation(s) for tempfile.
  name: Binarly TempFile API
  slug: binarly-tempfile-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The User API from Binarly — 3 operation(s) for user.
  name: Binarly User API
  slug: binarly-user-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The UserStorage API from Binarly — 2 operation(s) for userstorage.
  name: Binarly UserStorage API
  slug: binarly-userstorage-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Vulnerability API from Binarly — 2 operation(s) for vulnerability.
  name: Binarly Vulnerability API
  slug: binarly-vulnerability-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Custom Rules API from Binarly — 4 operation(s) for custom rules.
  name: Binarly Custom Rules API
  slug: binarly-custom-rules-api
arazzos:
- description: For a scanned image, export the full set of supply-chain assurance artifacts — CycloneDX and SPDX SBOMs, an OpenVEX VEX, a CBOM, and a findings report — for procurement and regulatory evidence.
  name: Generate supply-chain compliance artifacts with Binarly
  slug: binarly-compliance-artifacts
- description: Create (or reuse) a product, upload a firmware/binary image, run a scan, poll until it completes, then list the findings and pull a PDF report — the core CI/CD gate flow for the Binarly Transparency P
  name: Scan firmware in CI/CD with Binarly
  slug: binarly-scan-firmware
artifact_total: 52
collections:
- collection_type: open
  name: Binarly Assistant API
  slug: open-binarly-assistant-api
- collection_type: open
  name: Binarly Assistant Chart API
  slug: open-binarly-chart-api
- collection_type: open
  name: Binarly Assistant CustomRules API
  slug: open-binarly-customrules-api
- collection_type: open
  name: Binarly Assistant Escalation API
  slug: open-binarly-escalation-api
- collection_type: open
  name: Binarly Assistant File API
  slug: open-binarly-file-api
- collection_type: open
  name: Binarly Assistant Finding API
  slug: open-binarly-finding-api
- collection_type: open
  name: Binarly Assistant Grid API
  slug: open-binarly-grid-api
- collection_type: open
  name: Binarly Assistant Group API
  slug: open-binarly-group-api
- collection_type: open
  name: Binarly Assistant Image API
  slug: open-binarly-image-api
- collection_type: open
  name: Binarly Assistant Integration API
  slug: open-binarly-integration-api
- collection_type: open
  name: Binarly Assistant Notification API
  slug: open-binarly-notification-api
- collection_type: open
  name: Binarly Assistant Product API
  slug: open-binarly-product-api
- collection_type: open
  name: Binarly Assistant RoleBinding API
  slug: open-binarly-rolebinding-api
- collection_type: open
  name: Binarly Assistant Scan API
  slug: open-binarly-scan-api
- collection_type: open
  name: Binarly Assistant Search API
  slug: open-binarly-search-api
- collection_type: open
  name: Binarly Assistant Subscription API
  slug: open-binarly-subscription-api
- collection_type: open
  name: Binarly Assistant TempFile API
  slug: open-binarly-tempfile-api
- collection_type: open
  name: Binarly Assistant User API
  slug: open-binarly-user-api
- collection_type: open
  name: Binarly Assistant UserStorage API
  slug: open-binarly-userstorage-api
- collection_type: open
  name: Binarly Assistant Vulnerability API
  slug: open-binarly-vulnerability-api
common:
- group: commercial
  href: https://artifacts.apis.io/binarly/plans/binarly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/binarly-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.binarly.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/binarly/capabilities/binarly-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/binarly-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.binarly.io/
- group: agent
  href: https://artifacts.apis.io/binarly/mcp/binarly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/binarly-mcp.yml
- group: other
  href: https://artifacts.apis.io/binarly/overlays/binarly-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/binarly-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/binarly/security/binarly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/binarly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/binarly/security/binarly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binarly-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.binarly.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.binarly.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.binarly.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.binarly.io/user-guides/get-started/first-scan
- group: auth
  href: https://artifacts.apis.io/binarly/authentication/binarly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/binarly-authentication.yml
- group: operate
  href: https://artifacts.apis.io/binarly/changelog/binarly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/binarly-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.binarly.io/release-notes/release-cadence
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.binarly.io/release-notes/release-cadence
- group: agent
  href: https://artifacts.apis.io/binarly/llms/binarly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binarly-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.binarly.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.binarly.io/resource-center/finding-classes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/binarly-io
- group: operate
  title: ''
  type: Support
  url: https://docs.binarly.io/user-guides/about/customer-support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.binarly.io/packages
- group: start
  title: ''
  type: SignUp
  url: https://www.binarly.io/book-demo
- group: start
  title: ''
  type: Login
  url: https://docs.binarly.io/user-guides/get-started/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.binarly.io/legal-and-compliance
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.binarly.io/legal-and-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://trust.binarly.io/
- group: build
  href: https://artifacts.apis.io/binarly/packages/binarly-packages.yml
  title: ''
  type: Packages
  url: packages/binarly-packages.yml
- group: agent
  href: https://artifacts.apis.io/binarly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/binarly/arazzo/binarly-scan-firmware.yml
  title: ''
  type: Arazzo
  url: arazzo/binarly-scan-firmware.yml
- group: design
  href: https://artifacts.apis.io/binarly/arazzo/binarly-compliance-artifacts.yml
  title: ''
  type: Arazzo
  url: arazzo/binarly-compliance-artifacts.yml
- group: commercial
  href: https://artifacts.apis.io/binarly/terms/binarly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binarly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binarly/privacy/binarly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binarly-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/binarly/deprecation/binarly-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/binarly-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/binarly/compliance/binarly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/binarly-compliance.yml
- group: other
  href: https://artifacts.apis.io/binarly/eligibility/binarly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binarly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/binarly/data-license/binarly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binarly-data-license.yml
created: '2026-07-17'
description: Binarly is a firmware and software supply-chain security company whose Binarly Transparency Platform performs binary-native analysis of compiled software, firmware, and container images without requiring source code. It detects known and unknown vulnerabilities, hardcoded secrets, cryptographic materials, malicious code, and missing hardening mitigations across UEFI, bootloaders, Linux packages, and application binaries, then generates SBOM, VEX, CBOM, and PQC-compliance artifacts for supply-chain assurance. The platform exposes a REST API (v4, Keycloak/OIDC-authenticated) so producers can automate firmware scanning inside CI/CD pipelines and enterprise buyers can programmatically assess vendor software. Binarly also maintains open firmware-research tooling such as the FwHunt rule format and fwhunt-scan. The company was surfaced as a portfolio company of Canaan Partners.
finops:
- has_sources: true
  method: derived
  name: Binarly Finops
  primary_unit: ''
  service_category: ''
  slug: binarly-finops
  template: true
image: https://www.binarly.io/logo.svg
layout: provider
modified: '2026-10-06'
name: Binarly
nav: Providers
network: true
overview: 'Binarly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Assistant API, Chart API, Escalation API, and 17 more. Tagged areas include Company, Security, Firmware Security, Supply Chain Security, and Vulnerability Management.


  The Binarly catalog on APIs.io includes 1 Spectral governance ruleset.


  Binarly''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 30 more developer resources.'
plans:
- name: Binarly Plans Pricing
  plan_count: 3
  slug: binarly-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Binarly API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 8
  slug: binarly-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.54
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 46.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/binarly/binarly-2026-07-25T202957.png
security:
- kind: authentication
  name: Binarly Authentication
  slug: binarly-authentication
  summary_line: http/openIdConnect · 1 scheme
- kind: domain-security
  name: Binarly Domain Security
  slug: binarly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Binarly Trust Center
  slug: binarly-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Generate SBOM/VEX/CBOM compliance artifacts
  slug: binarly-generate-compliance-artifacts
- name: Scan firmware in a CI/CD pipeline
  slug: binarly-scan-firmware-cicd
- name: Triage and prioritize findings
  slug: binarly-triage-findings
slug: binarly
tags:
- Company
- Security
- Firmware Security
- Supply Chain Security
- Vulnerability Management
- SBOM
- Binary Analysis
- Post-Quantum Cryptography
- UEFI
- DevSecOps
website: https://www.binarly.io/
---
