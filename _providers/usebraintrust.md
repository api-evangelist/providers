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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 18.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://dashboard.app.usebraintrust.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public Braintrust network statistics.
  name: Braintrust (Talent Network) dashboard API
  slug: usebraintrust-dashboard-api
artifact_total: 7
collections:
- collection_type: open
  name: Braintrust Network Stats dashboard API
  slug: open-usebraintrust-dashboard-api
common:
- group: other
  href: https://artifacts.apis.io/usebraintrust/overlays/usebraintrust-network-stats-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usebraintrust-network-stats-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.usebraintrust.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usebraintrust.com/communitydocs/
- group: company
  title: ''
  type: Blog
  url: https://www.usebraintrust.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usebraintrust.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.usebraintrust.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.usebraintrust.com/auth/sign_up/
- group: start
  title: ''
  type: Login
  url: https://app.usebraintrust.com/auth/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usebraintrust.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usebraintrust.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/usebraintrust/llms/usebraintrust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usebraintrust-llms.txt
- group: agent
  href: https://artifacts.apis.io/usebraintrust/well-known/usebraintrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usebraintrust-well-known.yml
- group: operate
  href: https://artifacts.apis.io/usebraintrust/changelog/usebraintrust-changelog.yml
  title: Braintrust AIR release notes
  type: ChangeLog
  url: changelog/usebraintrust-changelog.yml
- group: design
  href: https://artifacts.apis.io/usebraintrust/conformance/usebraintrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usebraintrust-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.usebraintrust.com/products/air/compliance
- group: auth
  href: https://artifacts.apis.io/usebraintrust/security/usebraintrust-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usebraintrust-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/usebraintrust/security/usebraintrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebraintrust-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/usebraintrust/mcp/usebraintrust-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/usebraintrust-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usebraintrust/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/usebraintrust/privacy/usebraintrust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usebraintrust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usebraintrust/compliance/usebraintrust-compliance.yml
  title: ''
  type: Attestations
  url: compliance/usebraintrust-compliance.yml
created: '2026-07-17'
description: 'Braintrust (usebraintrust.com) is an AI-powered talent network and hiring platform founded in 2018 in San Francisco. It runs three enterprise products: Braintrust AIR, conversational AI interview software with semantic resume scoring and a third-party-audited bias posture; the Talent Marketplace, a network of 2M+ vetted professionals across engineering, ML, data science, design, and finance with zero agency markup; and Braintrust Nexus, enterprise workflow automation. The network is governed in part by the BTRST token, and its public Network Stats dashboard is backed by an open, unauthenticated JSON API captured in this profile. Distinct from braintrust.dev, the AI evaluation platform.'
examples:
- key_count: 3
  name: Braintrust (Talent Network) Dashboard Response
  slug: usebraintrust-dashboard-response
image: https://www.usebraintrust.com/braintrust-logo.png
layout: provider
modified: '2026-07-21'
name: Braintrust (Talent Network)
nav: Providers
network: true
overview: 'Braintrust (Talent Network) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: dashboard API. Tagged areas include Company, Talent Marketplace, AI Recruiting, Hiring, and Freelancing.


  The Braintrust (Talent Network) catalog on APIs.io includes 1 Spectral governance ruleset.


  Braintrust (Talent Network)''s developer surface includes documentation, engineering blog, pricing, support, signup flow, changelog, and 15 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Braintrust (Talent Network) API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: usebraintrust-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 30.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 16.9
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 31.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/usebraintrust/usebraintrust-2026-09-02T165230.png
security:
- kind: domain-security
  name: Braintrust (Talent Network) Domain Security
  slug: usebraintrust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Braintrust (Talent Network) Trust Center
  slug: usebraintrust-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: Read Braintrust network statistics
  slug: usebraintrust-network-stats
  url: https://artifacts.apis.io/usebraintrust/skills/usebraintrust-network-stats.md
slug: usebraintrust
tags:
- Company
- Talent Marketplace
- AI Recruiting
- Hiring
- Freelancing
- Workforce Automation
- BTRST Token
- Web3
website: https://www.usebraintrust.com
---
