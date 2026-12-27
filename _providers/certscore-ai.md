---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: certscore-ai Agentic Access
  operation_count: 15
  slug: certscore-ai-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 1
apis:
- description: Public API for CertScore.ai services.
  name: CertScore AI API
  slug: certscore-ai-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Auth API from certscore-ai — 2 operation(s) for auth.
  name: certscore-ai Auth API
  phrasing_intents:
  - id: requestReadOnlyApiKey
    intent: Request a read-only API key
    question: How do I get a read-only API key for my verified account?
  - id: checkIntegrationCredential
    intent: Check a bearer credential
    question: Does this bearer token have the scopes I need?
  phrasing_ops: 2
  slug: certscore-ai-auth-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Diagnostics API from certscore-ai — 1 operation(s) for diagnostics.
  name: certscore-ai Diagnostics API
  phrasing_intents:
  - id: getApiV2Health
    intent: Check API v2 connectivity
    question: Is the v2 API up and reachable?
  phrasing_ops: 1
  slug: certscore-ai-diagnostics-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Domains API from certscore-ai — 2 operation(s) for domains.
  name: certscore-ai Domains API
  phrasing_intents:
  - id: getLatestDomainScan
    intent: Get the latest public-safe scan for a domain
    question: What is the latest public-safe scan result for a domain?
  - id: getLatestDomainPreConsentCookiesTrackers
    intent: Get pre-consent cookies and trackers for a domain
    question: Which cookies and trackers were seen on a domain before the user consented?
  phrasing_ops: 2
  slug: certscore-ai-domains-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Findings API from certscore-ai — 2 operation(s) for findings.
  name: certscore-ai Findings API
  phrasing_intents:
  - id: listScanFindings
    intent: List projected findings for a scan
    question: Which findings were projected for a scan?
  - id: getScanFinding
    intent: Get one projected finding
    question: How do I read a single projected finding?
  phrasing_ops: 2
  slug: certscore-ai-findings-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Pulse API from certscore-ai — 1 operation(s) for pulse.
  name: certscore-ai Pulse API
  phrasing_intents:
  - id: getScanPulse
    intent: Get a scan's Pulse projection
    question: What does Pulse say about a scan's security posture?
  phrasing_ops: 1
  slug: certscore-ai-pulse-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Runtime Inventory API from certscore-ai — 4 operation(s) for runtime inventory.
  name: certscore-ai Runtime Inventory API
  phrasing_intents:
  - id: getReportEvidencePage
    intent: Read retained report evidence or the workpaper
    question: Can I read the privacy choices and notices workpaper from a scan?
  - id: getRetainedFormSnapshot
    intent: Download a retained form screenshot
    question: Can I download the masked screenshot of a form a user filled in?
  - id: getScanPreConsentCookiesTrackers
    intent: Read the pre-consent Cookies & Trackers table
    question: What cookies and trackers were seen before the user consented?
  - id: getLatestDomainPreConsentCookiesTrackers
    intent: Get the latest pre-consent cookies and trackers
    question: What cookies and trackers were found on a domain before users accepted consent?
  phrasing_ops: 4
  slug: certscore-ai-runtime-inventory-api
- baseURL: https://certscore.ai
  baseurl_source: declared
  description: The Scans API from certscore-ai — 7 operation(s) for scans.
  name: certscore-ai Scans API
  phrasing_intents:
  - id: createScan
    intent: Start or reuse a public-web scan
    question: How do I submit a URL for a CertScore public-web scan?
  - id: getScan
    intent: Get a scan's full resource
    question: What is the full result of a scan I submitted?
  - id: getScanStatus
    intent: Check a scan's job status
    question: Has my scan finished yet?
  - id: getScanDiagnostics
    intent: Get scan phase diagnostics
    question: What phase diagnostics were recorded during the scan?
  - id: getReportEvidencePage
    intent: Get report evidence for a scan
    question: Where is the retained report evidence for a scan?
  - id: getRetainedFormSnapshot
    intent: Download a retained form screenshot
    question: Can I download a masked screenshot of a form from a scan?
  - id: getScanPreConsentCookiesTrackers
    intent: Get cookies and trackers before consent
    question: Which cookies and trackers were found before the user consented?
  phrasing_ops: 7
  slug: certscore-ai-scans-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/certscore-ai/capabilities/certscore-ai-capability-edges.yml
  title: certscore-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/certscore-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/certscore-ai/agentic-access/certscore-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certscore-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/certscore-ai/rate-limits/certscore-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/certscore-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/certscore-ai/rules/certscore-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/certscore-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/certscore-ai/json-ld/certscore-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/certscore-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/certscore-ai/vocabulary/certscore-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/certscore-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/certscore-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/certscore-ai/data-model/certscore-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certscore-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/certscore-ai/authentication/certscore-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certscore-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/certscore-ai/errors/certscore-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/certscore-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/certscore-ai/conformance/certscore-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certscore-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/certscore-ai/llms/certscore-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certscore-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/certscore-ai/mcp/certscore-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/certscore-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/certscore-ai/mcp/certscore-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/certscore-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/certscore-ai/well-known/certscore-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/certscore-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/certscore-ai/well-known/certscore-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/certscore-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/certscore-ai/hosts/certscore-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certscore-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/certscore-ai/vendors/certscore-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certscore-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/certscore-ai/packages/certscore-ai-packages.yml
  title: ''
  type: Packages
  url: packages/certscore-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/certscore-ai/security/certscore-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certscore-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certscore-ai/security/certscore-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certscore-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certscore.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://certscore.ai/developers/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://certscore.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://certscore.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://certscore.ai/developers/quickstart
- group: start
  title: ''
  type: Login
  url: https://certscore.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://certscore.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://certscore.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://certscore.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://certscore.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://certscore.ai/trust
- group: operate
  title: ''
  type: ChangeLog
  url: https://certscore.ai/releases
- group: company
  title: ''
  type: Newsroom
  url: https://certscore.ai/press
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@certscore/sdk
- group: commercial
  href: https://artifacts.apis.io/certscore-ai/terms/certscore-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certscore-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certscore-ai/privacy/certscore-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certscore-ai-privacy-policy.yml
created: '2026-10-29'
description: CertScore.ai provides automated privacy and security scanning for public websites, detecting cookies, trackers, consent mechanisms, and privacy policy signals. Users can run free scans, review detailed evidence, and integrate findings into compliance workflows, helping organizations understand data collection practices and improve transparency for visitors.
image: https://certscore.ai/images/social/website-privacy-scanner.png
jsonld:
- class_count: 36
  name: Certscore Ai Context
  property_count: 263
  slug: certscore-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.certscore.ai requiring OAuth.
  name: certscore-ai MCP Server
  slug: certscore-ai-mcp-yml
modified: '2026-10-29'
name: certscore-ai
nav: Providers
network: true
overview: 'certscore-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Diagnostics API, Domains API, and 5 more. Tagged areas include Company, Privacy, Security, Scanning, and Compliance.


  The certscore-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  certscore-ai''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, changelog, and 31 more developer resources.'
random_paper: 17
rate_limits:
- limit_count: 2
  name: certscore-ai Rate Limits
  slug: certscore-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: certscore-ai API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: certscore-ai-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.1
  coverage:
    artifact_dirs: 32
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/certscore-ai/certscore-ai-2026-11-03T123732.png
security:
- kind: authentication
  name: certscore-ai Authentication
  slug: certscore-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: certscore-ai Domain Security
  slug: certscore-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: certscore-ai Vulnerability Disclosure
  slug: certscore-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: certscore-ai-scan-site
  slug: certscore-ai-scan-site
  url: https://artifacts.apis.io/certscore-ai/skills/certscore-ai-scan-site.md
slug: certscore-ai
tags:
- Company
- Privacy
- Security
- Scanning
- Compliance
website: https://certscore.ai/
---
