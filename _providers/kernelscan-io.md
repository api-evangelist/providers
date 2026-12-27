---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 7
  name: KernelScan Agentic Access
  operation_count: 85
  slug: kernelscan-io-agentic-access
  summary_line: 85 operations · 51 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Submit a kernel .config and retrieve its CycloneDX VEX report.
  name: KernelScan Analysis API
  slug: kernelscan-io-analysis-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Registration, login, API keys, and account management.
  name: KernelScan Auth API
  slug: kernelscan-io-auth-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: The billing API from KernelScan — 9 operation(s) for billing.
  name: KernelScan Billing API
  slug: kernelscan-io-billing-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: 'Pre-CVE candidates: kernel fixes nominated for a CVE that is not published yet (Pro and Enterprise plans).'
  name: KernelScan Cve Candidates API
  slug: kernelscan-io-cve-candidates-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Search and read Linux kernel CVEs.
  name: KernelScan Cves API
  slug: kernelscan-io-cves-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: The oauth API from KernelScan — 5 operation(s) for oauth.
  name: KernelScan OAuth API
  slug: kernelscan-io-oauth-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: The Products API from KernelScan — 6 operation(s) for products.
  name: KernelScan Products API
  slug: kernelscan-io-products-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Public sample / showcase analyses.
  name: KernelScan Samples API
  slug: kernelscan-io-samples-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Product security factors that contextualize CVE impact.
  name: KernelScan Security Factors API
  slug: kernelscan-io-security-factors-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: Contact and feedback endpoints.
  name: KernelScan Support API
  slug: kernelscan-io-support-api
- baseURL: https://kernelscan.io
  baseurl_source: declared
  description: The teams API from KernelScan — 4 operation(s) for teams.
  name: KernelScan Teams API
  slug: kernelscan-io-teams-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/kernelscan-io/capabilities/kernelscan-io-capability-edges.yml
  title: KernelScan Business Capability Map
  type: CapabilityMap
  url: capabilities/kernelscan-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kernelscan-io/agentic-access/kernelscan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kernelscan-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kernelscan-io/rules/kernelscan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kernelscan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kernelscan-io/json-ld/kernelscan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kernelscan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kernelscan-io/vocabulary/kernelscan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kernelscan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kernelscan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kernelscan-io/data-model/kernelscan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kernelscan-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://kernelscan.io/contact
- group: design
  href: https://artifacts.apis.io/kernelscan-io/errors/kernelscan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kernelscan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kernelscan-io/conformance/kernelscan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kernelscan-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kernelscan-io/well-known/kernelscan-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kernelscan-io-security.txt
- group: agent
  href: https://artifacts.apis.io/kernelscan-io/well-known/kernelscan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kernelscan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kernelscan-io/hosts/kernelscan-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kernelscan-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kernelscan-io/security/kernelscan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kernelscan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kernelscan-io/security/kernelscan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kernelscan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kernelscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kernelscan.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kernelscan.io/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://kernelscan.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/kernelscan/kernelscan-dt-plugin/releases/latest
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kernelscan.io/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kernelscan.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kernelscan.io/enterprise
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kernelscan
created: '2026-11-13'
description: KernelScan provides AI‑powered Linux kernel CVE intelligence, offering real‑time vulnerability analysis, VEX reports, and contextual risk assessments for kernel configurations. Users can upload .config files to receive CycloneDX VEX outputs, browse a searchable CVE database, and subscribe to daily digests. The platform includes free and paid tiers, with enterprise options for custom pricing and invoicing.
image: https://kernelscan.io/static/og-image.png
json_schemas:
- name: Body_analyze_api_analyze_post
  property_count: 2
  slug: kernelscan-io-body-analyze-api-analyze-post
- name: Body_upload_config_api_configs_uploads_post
  property_count: 1
  slug: kernelscan-io-body-upload-config-api-configs-uploads-post
jsonld:
- class_count: 4
  name: Kernelscan Io Context
  property_count: 6
  slug: kernelscan-io-context
layout: provider
modified: '2026-11-13'
name: KernelScan
nav: Providers
network: true
overview: 'KernelScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analysis API, Auth API, Billing API, and 8 more. Tagged areas include Security, Linux, CVE, Artificial Intelligence, and Vulnerabilities.


  The KernelScan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KernelScan''s developer surface includes documentation, API reference, engineering blog, changelog, pricing, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: KernelScan API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: kernelscan-io-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 57.9
    developer_ergonomics: 20.3
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kernelscan-io/kernelscan-io-2026-12-08T222636.png
security:
- kind: domain-security
  name: KernelScan Domain Security
  slug: kernelscan-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: KernelScan Vulnerability Disclosure
  slug: kernelscan-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: kernelscan-io-analyze-workflow
  slug: kernelscan-io-analyze-workflow
  url: https://artifacts.apis.io/kernelscan-io/skills/kernelscan-io-analyze-workflow.md
- name: kernelscan-io-auth-login-flow
  slug: kernelscan-io-auth-login-flow
  url: https://artifacts.apis.io/kernelscan-io/skills/kernelscan-io-auth-login-flow.md
- name: kernelscan-io-product-crud
  slug: kernelscan-io-product-crud
  url: https://artifacts.apis.io/kernelscan-io/skills/kernelscan-io-product-crud.md
slug: kernelscan-io
tags:
- Security
- Linux
- CVE
- Artificial Intelligence
- Vulnerabilities
website: https://kernelscan.io/
---
