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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: documented
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: satohub-ai Agentic Access
  operation_count: 100
  slug: satohub-ai-agentic-access
  summary_line: 100 operations · 33 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Weekly on-chain measurements per venue, chain and lifecycle stage. Nothing in these responses may be summed — read each venue's unit first.
  name: satohub-ai Agent Economy API
  slug: satohub-ai-agent-economy-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Embeddable badges — SVG, or the shields.io endpoint-badge JSON. No key, hotlinkable.
  name: satohub-ai Badges API
  slug: satohub-ai-badges-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Sato Check: what a package, MCP server, skill, repo or x402 endpoint can do with an agent''s keys and funds. A profile describes what was read and run, with dates — never a safety rating.'
  name: satohub-ai Check API
  slug: satohub-ai-check-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Maintainers proving control of a listing they own.
  name: satohub-ai Claims API
  slug: satohub-ai-claims-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: 'create-sato-agent: a runnable agent repo from a goal, generated from a nightly-checked template. The goal is never stored.'
  name: satohub-ai Create API
  slug: satohub-ai-create-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: The catalog of components agents are built from.
  name: satohub-ai Directory API
  slug: satohub-ai-directory-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Per-agent ERC-8004 checks: what each registered agent declares and whether its declared endpoints answered Sato Hub''s daily check, plus the evidence documents behind Sato Hub''s onchain attestations. R'
  name: satohub-ai Erc8004 API
  slug: satohub-ai-erc8004-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Published agent packages. A listing is a public VIEW of one sealed, immutable version — allowlisted version fields plus secret-scanned owner fields, bound to the version's digest. Public reads need no
  name: satohub-ai Listings API
  slug: satohub-ai-listings-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: One check before an agent installs, connects or pays. A verdict names what was checked and when — never that anything is safe.
  name: satohub-ai Preflight API
  slug: satohub-ai-preflight-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Private agent projects and their immutable sealed versions. Owner-only: every operation resolves the owner from the Privy bearer, never from a body field, and a caller who does not own the object gets'
  name: satohub-ai Projects API
  slug: satohub-ai-projects-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Registered onchain agents and their passports.
  name: satohub-ai Registry API
  slug: satohub-ai-registry-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: Map a repository URL or package name to its listing. Exact match only.
  name: satohub-ai Resolve API
  slug: satohub-ai-resolve-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: 'Sato Route. A route is a RECOMMENDATION: the venue is chosen by liveness, verification state and quoted price as those fields read on the date in `checked_at`, and `chosen_by` names every field it was'
  name: satohub-ai Route API
  slug: satohub-ai-route-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: 'Sato Bot. A goal in plain words in, a BUILD PLAN out: the goal restated, a stack of real directory listings each carrying its Sato Score and `sato_url`, a deploy spec and a Preflight verdict per item,'
  name: satohub-ai Satobot API
  slug: satohub-ai-satobot-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: 'Sato Scan: a reading of a payee address, and the marks Sato Scan holds, before money moves. A reading describes what was found and what was not checked; no record on an address is not a statement that'
  name: satohub-ai Scan API
  slug: satohub-ai-scan-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 3
  description: Response signing. Every Preflight verdict and every Sato Route decision is returned with a detached Ed25519 signature — `Sato-Signature` over the exact response bytes plus `Sato-Signed-At`, and the sa
  name: satohub-ai Signing API
  slug: satohub-ai-signing-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Crypto-relevant agent skills with static disclosures — what a skill declares and does. Descriptions, never safety verdicts.
  name: satohub-ai Skills API
  slug: satohub-ai-skills-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Sato Swap. One call chooses the venue, discloses that venue's own fee sentence verbatim, checks four targets — both tokens, the venue endpoint and the recipient — against the caller's policy, simulate
  name: satohub-ai Swap API
  slug: satohub-ai-swap-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Incremental mirroring.
  name: satohub-ai Sync API
  slug: satohub-ai-sync-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The x402 API from satohub-ai — 3 operation(s) for x402.
  name: satohub-ai X402 API
  slug: satohub-ai-x402-api
- baseURL: https://satohub.ai
  baseurl_source: declared
  description: An evidence-ranked index of the sellers who take x402 payments. Every reading is dated and carries its method; `unknown` means no reading is held, never a failure.
  name: satohub-ai X402 Merchants API
  slug: satohub-ai-x402-merchants-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/satohub-ai/capabilities/satohub-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/satohub-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-ethereum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satohub-ai-ethereum-security.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/agentic-access/satohub-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/satohub-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/rules/satohub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/satohub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/json-ld/satohub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/satohub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/satohub-ai/vocabulary/satohub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/satohub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/satohub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/data-model/satohub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/satohub-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/authentication/satohub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satohub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/lifecycle/satohub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/satohub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/errors/satohub-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/satohub-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/satohub-ai/conformance/satohub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/satohub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/satohub-ai/llms/satohub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satohub-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/mcp/satohub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/satohub-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satohub-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/satohub-ai/well-known/satohub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satohub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/hosts/satohub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satohub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/vendors/satohub-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satohub-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/satohub-ai/packages/satohub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/satohub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/satohub-ai/packages/satohub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/satohub-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://satohub.ai/status
- group: start
  title: ''
  type: SignUp
  url: https://satohub.ai/agents/register
- group: auth
  title: ''
  type: Security
  url: https://satohub.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://satohub.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://satohub.ai/changelog
- group: auth
  href: https://artifacts.apis.io/satohub-ai/security/satohub-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/satohub-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satohub-ai/security/satohub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satohub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satohub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://satohub.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://satohub.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://satohub.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://satohub.ai/about
- group: company
  title: ''
  type: Blog
  url: https://satohub.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satohubai
- group: commercial
  title: ''
  type: Pricing
  url: https://satohub.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satohub.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satohub.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/satohub-ai/terms/satohub-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satohub-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satohub-ai/privacy/satohub-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satohub-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/satohub-ai/ai-preferences/satohub-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/satohub-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/satohub-ai/data-license/satohub-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/satohub-ai-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-skill
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-grok-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/satohubai/sato-agent
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/satohubai/sato-hub-integrations
- group: agent
  title: ''
  type: AgentSkills
  url: https://satohub.ai/.well-known/skills/index.json
created: '2026-10-30'
description: Sato Hub is a daily-rebuilt, evidence-scored index of on‑chain AI agents, listing frameworks, MCP servers, wallets, payment rails and data tools. It provides install checks, agent‑economy metrics, and a searchable directory of 488 scored listings across 28 chains. The platform has no token and is dedicated to transparent AI agent tooling.
image: https://satohub.ai/brand/satohub-logo-1024.png
json_schemas:
- name: facts
  property_count: 0
  slug: satohub-ai-facts
- name: interpretation
  property_count: 4
  slug: satohub-ai-interpretation
- name: needs-input
  property_count: 6
  slug: satohub-ai-needs-input
- name: release
  property_count: 0
  slug: satohub-ai-release
- name: scan-recipient
  property_count: 0
  slug: satohub-ai-scan-recipient
- name: swap-receipt
  property_count: 0
  slug: satohub-ai-swap-receipt
- name: token-resolve
  property_count: 0
  slug: satohub-ai-token-resolve
- name: Sealed agent version (sato.version/v1)
  property_count: 21
  slug: satohub-ai-version
jsonld:
- class_count: 3
  name: Satohub Ai Context
  property_count: 31
  slug: satohub-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at satohub.ai.
  name: satohub-ai MCP Server
  slug: satohub-ai-mcp-yml
modified: '2026-10-30'
name: satohub-ai
nav: Providers
network: true
overview: 'satohub-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent Economy API, Badges API, Check API, and 18 more. Tagged areas include Company, Artificial Intelligence, Blockchain, Cryptocurrency, and Agents.


  The satohub-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  satohub-ai''s developer surface includes authentication, signup flow, changelog, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: satohub-ai API Rules
  rule_count: 67
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 12
  slug: satohub-ai-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.07
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.6
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/satohub-ai/satohub-ai-2026-11-03T142735.png
security:
- kind: authentication
  name: satohub-ai Authentication
  slug: satohub-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: satohub-ai Domain Security
  slug: satohub-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: satohub-ai Vulnerability Disclosure
  slug: satohub-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-directory-json
  slug: satohub-ai-get-directory-json
slug: satohub-ai
tags:
- Company
- Artificial Intelligence
- Blockchain
- Cryptocurrency
- Agents
website: https://satohub.ai/
---
