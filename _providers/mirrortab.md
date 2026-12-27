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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MirrorTab Agentic Access
  operation_count: 3
  slug: mirrortab-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.mirrortab.com
  baseurl_source: declared
  description: Create, list, and remove MirrorTab browser sessions.
  name: MirrorTab Sessions API
  slug: mirrortab-sessions-api
artifact_total: 7
collections:
- collection_type: open
  name: MirrorTab Sessions API
  slug: open-mirrortab-sessions-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mirrortab.com/press
- group: other
  href: https://artifacts.apis.io/mirrortab/overlays/mirrortab-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mirrortab-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mirrortab/agentic-access/mirrortab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mirrortab-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.mirrortab.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/MirrorTab/api_v1
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/MirrorTab/api_v1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MirrorTab
- group: start
  title: ''
  type: Login
  url: https://mirrortab.com/API
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mirrortab.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mirrortab.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/mirrortab/mcp/mirrortab-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mirrortab-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mirrortab/llms/mirrortab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mirrortab-llms.txt
- group: agent
  href: https://artifacts.apis.io/mirrortab/well-known/mirrortab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mirrortab-well-known.yml
- group: design
  href: https://artifacts.apis.io/mirrortab/lifecycle/mirrortab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mirrortab-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/mirrortab/security/mirrortab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirrortab-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mirrortab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/mirrortab/authentication/mirrortab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mirrortab-authentication.yml
- group: other
  href: https://artifacts.apis.io/mirrortab/privacy/mirrortab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mirrortab-privacy-policy.yml
created: '2026-07-17'
description: MirrorTab is a cybersecurity company that stops automated attacks against web applications and APIs by serving the application through an isolated, server-side rendered browser session so the DOM, code, and data are never exposed to the end browser. Rather than detecting bots, it removes the surface they operate on, blocking credential stuffing, agentic-AI automation, man-in-the-browser attacks, malicious extensions, XSS, formjacking, clickjacking, and CSRF without endpoint agents or application code changes. MirrorTab is edge-driven and integrates alongside existing CDNs, WAFs, and fraud platforms. Founded by the CTO and co-founder of Honey (acquired by PayPal), the company also publishes a public v1 REST API to programmatically create, list, and remove MirrorTab browser sessions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mirrortab.png
layout: provider
modified: '2026-10-06'
name: MirrorTab
nav: Providers
network: true
overview: 'MirrorTab publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Sessions API. Tagged areas include Company, Enterprise, Security, Cybersecurity, and Bot Mitigation.


  The MirrorTab catalog on APIs.io includes 1 Spectral governance ruleset.


  MirrorTab''s developer surface includes engineering blog, documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MirrorTab API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: mirrortab-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mirrortab/mirrortab-2026-08-07T183736.png
security:
- kind: authentication
  name: MirrorTab Authentication
  slug: mirrortab-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MirrorTab Domain Security
  slug: mirrortab-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Create and share a MirrorTab session
  slug: mirrortab-create-and-share-session
  url: https://artifacts.apis.io/mirrortab/skills/mirrortab-create-and-share-session.md
slug: mirrortab
tags:
- Company
- Enterprise
- Security
- Cybersecurity
- Bot Mitigation
- Fraud Prevention
- Browser Isolation
- Anti-Automation
website: https://www.mirrortab.com
---
