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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CertiK Agentic Access
  operation_count: 4
  slug: certik-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://partner.certik-skynet.com
  baseurl_source: declared
  description: Skynet multi-metric project security scores.
  name: CertiK Security Score API
  slug: certik-security-score-api
- baseURL: https://partner.certik-skynet.com
  baseurl_source: declared
  description: Real-time on-chain token contract security analysis.
  name: CertiK Token Scan API
  slug: certik-token-scan-api
artifact_total: 12
collections:
- collection_type: open
  name: CertiK Partner (Skynet) Security Score API
  slug: open-certik-security-score-api
- collection_type: open
  name: CertiK Partner (Skynet) Security Score Token Scan API
  slug: open-certik-token-scan-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.certik-skynet.com/public-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.certik-skynet.com/public-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.certik-skynet.com/public-docs/apis/security-score
- group: auth
  href: https://artifacts.apis.io/certik/authentication/certik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certik-authentication.yml
- group: agent
  href: https://artifacts.apis.io/certik/agentic-access/certik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certik-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/certik/mcp/certik-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/certik-mcp.yml
- group: agent
  href: https://artifacts.apis.io/certik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/certik/llms/certik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certik-llms.txt
- group: design
  href: https://artifacts.apis.io/certik/errors/certik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/certik-problem-types.yml
- group: design
  href: https://artifacts.apis.io/certik/conventions/certik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/certik-conventions.yml
- group: design
  href: https://artifacts.apis.io/certik/data-model/certik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certik-data-model.yml
- group: design
  href: https://artifacts.apis.io/certik/conformance/certik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certik-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.certik.com/company/trust-and-security
- group: auth
  href: https://artifacts.apis.io/certik/security/certik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/certik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/certik/security/certik-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certik-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.certik.com/company/bug-bounty
- group: auth
  href: https://artifacts.apis.io/certik/security/certik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certik-domain-security.yml
- group: design
  href: https://artifacts.apis.io/certik/lifecycle/certik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/certik-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/certik/changelog/certik-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/certik-changelog.yml
- group: other
  href: https://artifacts.apis.io/certik/overlays/certik-skynet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/certik-skynet-overlay.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.certik.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CertiKProject
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certik.com/company/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:APIsupport@certik.com
- group: company
  title: ''
  type: Website
  url: https://www.certik.com/
- group: other
  href: https://artifacts.apis.io/certik/privacy/certik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certik/compliance/certik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/certik-compliance.yml
created: '2026-07-17'
description: 'CertiK is a leading Web3 security platform that combines AI, formal verification, and expert audits to secure blockchain protocols and smart contracts. Its Partner (Skynet) API exposes CertiK''s security intelligence to integrators: the Skynet Security Score API returns comprehensive, multi-metric security scores for blockchain projects (score, rank, tier, percentile, highlights and alerts), and the Token Scan API returns real-time on-chain security analysis of token contracts across major chains (token info, market and holder data, a SkyKnight score, and a severity-ranked security summary). Access is by partner API key issued by the CertiK Business Team, sent in the X-Certik-Api-Key header against https://partner.certik-skynet.com. CertiK is a portfolio company of Insight Partners, Lightspeed Venture Partners, SoftBank Vision Fund and Wing Venture Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/certik.png
layout: provider
modified: '2026-07-18'
name: CertiK
nav: Providers
network: true
overview: 'CertiK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Security Score API and Token Scan API. Tagged areas include Company, Cybersecurity, Web3, Blockchain, and Smart Contract Security.


  The CertiK catalog on APIs.io includes 1 Spectral governance ruleset.


  CertiK''s developer surface includes documentation, API reference, authentication, changelog, engineering blog, support, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: CertiK API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: certik-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 36.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.82
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 15.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/certik/certik-2026-07-25T205001.png
security:
- kind: authentication
  name: CertiK Authentication
  slug: certik-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CertiK Domain Security
  slug: certik-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CertiK Vulnerability Disclosure
  slug: certik-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: CertiK Trust Center
  slug: certik-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 2
skills:
- name: Check a project's Skynet security score
  slug: certik-check-project-security-score
  url: https://artifacts.apis.io/certik/skills/certik-check-project-security-score.md
- name: Scan a token contract for risk
  slug: certik-scan-token-contract
  url: https://artifacts.apis.io/certik/skills/certik-scan-token-contract.md
slug: certik
tags:
- Company
- Cybersecurity
- Web3
- Blockchain
- Smart Contract Security
- Security Auditing
- Threat Intelligence
website: https://www.certik.com/
---
