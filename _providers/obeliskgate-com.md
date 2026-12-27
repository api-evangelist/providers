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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 11
  name: VaultSpark Studios Agentic Access
  operation_count: 97
  slug: obeliskgate-com-agentic-access
  summary_line: 97 operations · 61 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: The universal Obelisk account — one identity across every app.
  name: VaultSpark Studios Account API
  slug: obeliskgate-com-account-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Register, key-bind, verify, publish, suspend, recover, and revoke AI agents, bots, automations, devices, and agent teams without claiming that behavior proves non-humanness.
  name: VaultSpark Studios Agent Identity API
  slug: obeliskgate-com-agent-identity-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Self-serve OAuth/OIDC client registration — the developer portal (/account/apps) + its API.
  name: VaultSpark Studios App Registration API
  slug: obeliskgate-com-app-registration-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Passkey-first sign-in + OIDC.
  name: VaultSpark Studios Auth API
  slug: obeliskgate-com-auth-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Reach the team.
  name: VaultSpark Studios Contact API
  slug: obeliskgate-com-contact-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Verify an address on the signed-in account without creating, merging or upgrading sessions.
  name: VaultSpark Studios Email Verification API
  slug: obeliskgate-com-email-verification-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: 'Federated Credential Management: the browser shows the Obelisk account chooser inline on a registered relying party''s page and hands it a signed ID token. No redirect, no popup, third-party-cookie-pro'
  name: VaultSpark Studios Fedcm API
  slug: obeliskgate-com-fedcm-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: 'Obelisk''s SAML 2.0 identity provider: metadata is published and assertions are signed, but no SAML service provider can be connected on the hosted Gate yet. Use OpenID Connect to sign in to other tool'
  name: VaultSpark Studios Federation API
  slug: obeliskgate-com-federation-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Obelisk's public Model Context Protocol tool server — read-only trust tools over JSON-RPC 2.0, plus the plain catalogue.
  name: VaultSpark Studios MCP API
  slug: obeliskgate-com-mcp-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Register a business/website for its own Obelisk Rating; manage a team.
  name: VaultSpark Studios Organizations API
  slug: obeliskgate-com-organizations-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: 'The on-top layer: each project''s own per-user profile slice, scoped to its OIDC client.'
  name: VaultSpark Studios Project Profile API
  slug: obeliskgate-com-project-profile-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Public receipt-by-hash lookup with sorted-Merkle inclusion proofs against the tamper-evident ledger. By-hash only — no enumeration.
  name: VaultSpark Studios Proof API
  slug: obeliskgate-com-proof-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: Public-safe product history for humans and agents, bound to the revision serving it when deploy metadata is available.
  name: VaultSpark Studios Release History API
  slug: obeliskgate-com-release-history-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: The public website posture scan (the same engine behind the org Rating).
  name: VaultSpark Studios Scan API
  slug: obeliskgate-com-scan-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: The verified “Secured by Obelisk Gate” seal + per-site verification pages.
  name: VaultSpark Studios Seal API
  slug: obeliskgate-com-seal-api
- baseURL: https://obeliskgate.com
  baseurl_source: declared
  description: 'Studio-wide Obelisk rollout truth: declared, observed, required, migration cargo, and receipt-backed acknowledgement state.'
  name: VaultSpark Studios Studio Ecosystem API
  slug: obeliskgate-com-studio-ecosystem-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/obeliskgate-com/capabilities/obeliskgate-com-capability-edges.yml
  title: VaultSpark Studios Business Capability Map
  type: CapabilityMap
  url: capabilities/obeliskgate-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obeliskgate-com/agentic-access/obeliskgate-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obeliskgate-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/obeliskgate-com/plans/obeliskgate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obeliskgate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/obeliskgate-com/rules/obeliskgate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/obeliskgate-com-rules.yml
- group: design
  href: https://artifacts.apis.io/obeliskgate-com/vocabulary/obeliskgate-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obeliskgate-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/obeliskgate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/obeliskgate-com/changelog/obeliskgate-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/obeliskgate-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://obeliskgate.com/trust
- group: design
  href: https://artifacts.apis.io/obeliskgate-com/errors/obeliskgate-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obeliskgate-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obeliskgate-com/conformance/obeliskgate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obeliskgate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obeliskgate-com/llms/obeliskgate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obeliskgate-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/obeliskgate-com/well-known/obeliskgate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obeliskgate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/obeliskgate-com/well-known/obeliskgate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obeliskgate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/obeliskgate-com/hosts/obeliskgate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obeliskgate-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://obeliskgate.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://obeliskgate.com/changelog
- group: auth
  href: https://artifacts.apis.io/obeliskgate-com/authentication/obeliskgate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obeliskgate-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/obeliskgate-com/security/obeliskgate-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/obeliskgate-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/obeliskgate-com/security/obeliskgate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obeliskgate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obeliskgate-com/security/obeliskgate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obeliskgate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obeliskgate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://obeliskgate.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://obeliskgate.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://obeliskgate.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://obeliskgate.com/pricing
- group: company
  title: ''
  type: About
  url: https://obeliskgate.com/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://obeliskgate.com/help
- group: operate
  title: ''
  type: Status
  url: https://obeliskgate.com/status
- group: operate
  title: ''
  type: Roadmap
  url: https://obeliskgate.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obeliskgate.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obeliskgate.com/legal/privacy
created: '2026-11-20'
description: Obelisk, built by VaultSpark Studios LLC, offers a hosted sign‑in service using passkeys for people and OAuth for AI agents. It provides tamper‑evident, hash‑chained receipts for sign‑ins, tokens and grants, enabling full‑circle security that can be verified by users. The platform includes MCP authorization for AI agents, SAML integrations, and a transparent ledger of authentication events, aiming to replace passwords with stronger, provable identity mechanisms.
image: https://obeliskgate.com/og/home.png
layout: provider
modified: '2026-11-20'
name: VaultSpark Studios
nav: Providers
network: true
overview: 'VaultSpark Studios publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Agent Identity API, App Registration API, and 13 more. Tagged areas include Authentication, Security, Identity, Passkeys, and Artificial Intelligence.


  The VaultSpark Studios catalog on APIs.io includes 1 Spectral governance ruleset.


  VaultSpark Studios'' developer surface includes changelog, authentication, documentation, API reference, pricing, status page, and 25 more developer resources.'
plans:
- name: VaultSpark Studios Plans Pricing
  plan_count: 5
  slug: obeliskgate-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: VaultSpark Studios API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: obeliskgate-com-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VaultSpark Studios Authentication
  slug: obeliskgate-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: VaultSpark Studios Domain Security
  slug: obeliskgate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VaultSpark Studios Vulnerability Disclosure
  slug: obeliskgate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: VaultSpark Studios Trust Center
  slug: obeliskgate-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 6
skills:
- name: obeliskgate-com-acknowledge-migration
  slug: obeliskgate-com-acknowledge-migration
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-acknowledge-migration.md
- name: obeliskgate-com-add-website-and-scan
  slug: obeliskgate-com-add-website-and-scan
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-add-website-and-scan.md
- name: obeliskgate-com-create-org-add-website-scan
  slug: obeliskgate-com-create-org-add-website-scan
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-create-org-add-website-scan.md
- name: obeliskgate-com-mcp-initialize-and-list-tools
  slug: obeliskgate-com-mcp-initialize-and-list-tools
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-mcp-initialize-and-list-tools.md
- name: obeliskgate-com-project-profile-update
  slug: obeliskgate-com-project-profile-update
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-project-profile-update.md
- name: obeliskgate-com-register-app
  slug: obeliskgate-com-register-app
  url: https://artifacts.apis.io/obeliskgate-com/skills/obeliskgate-com-register-app.md
slug: obeliskgate-com
tags:
- Authentication
- Security
- Identity
- Passkeys
- Artificial Intelligence
website: https://obeliskgate.com/
---
