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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Mail Security Tools Agentic Access
  operation_count: 6
  slug: mailsecuritytools-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.mailsecuritytools.com
  baseurl_source: declared
  description: The Bulk Score API from Mail Security Tools — 1 operation(s) for bulk score.
  name: Mail Security Tools Bulk Score API
  slug: mailsecuritytools-com-bulk-score-api
- baseURL: https://api.mailsecuritytools.com
  baseurl_source: declared
  description: The Email Check API from Mail Security Tools — 1 operation(s) for email check.
  name: Mail Security Tools Email Check API
  slug: mailsecuritytools-com-email-check-api
- baseURL: https://api.mailsecuritytools.com
  baseurl_source: declared
  description: The Fix Plan API from Mail Security Tools — 1 operation(s) for fix plan.
  name: Mail Security Tools Fix Plan API
  slug: mailsecuritytools-com-fix-plan-api
- baseURL: https://api.mailsecuritytools.com
  baseurl_source: declared
  description: The Score API from Mail Security Tools — 2 operation(s) for score.
  name: Mail Security Tools Score API
  slug: mailsecuritytools-com-score-api
- baseURL: https://api.mailsecuritytools.com
  baseurl_source: declared
  description: The Watch API from Mail Security Tools — 1 operation(s) for watch.
  name: Mail Security Tools Watch API
  slug: mailsecuritytools-com-watch-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/mailsecuritytools-com/agentic-access/mailsecuritytools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailsecuritytools-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mailsecuritytools-com/rules/mailsecuritytools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailsecuritytools-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/mailsecuritytools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailsecuritytools-com/errors/mailsecuritytools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailsecuritytools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailsecuritytools-com/conformance/mailsecuritytools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailsecuritytools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailsecuritytools-com/llms/mailsecuritytools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailsecuritytools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailsecuritytools-com/well-known/mailsecuritytools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailsecuritytools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailsecuritytools-com/hosts/mailsecuritytools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailsecuritytools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailsecuritytools-com/vendors/mailsecuritytools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailsecuritytools-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://mailsecuritytools.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://mailsecuritytools.com/dmarc-setup/
- group: auth
  href: https://artifacts.apis.io/mailsecuritytools-com/security/mailsecuritytools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailsecuritytools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailsecuritytools.com/
created: '2026-11-17'
description: Mail Security Tools is a directory of email‑security products and MSP tools, providing free checks, guides, and rankings for DMARC, SPF, DKIM, phishing simulation, backup, and more. Published by DME Computer Services in Omaha, Nebraska, the site curates over 99 tools with detailed feature notes and offers a free domain‑security checklist.
image: https://mailsecuritytools.com/og.png
layout: provider
modified: '2026-11-17'
name: Mail Security Tools
nav: Providers
network: true
overview: 'Mail Security Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bulk Score API, Email Check API, Fix Plan API, and 2 more. Tagged areas include Email Security, Directory, DMARC, and MSP.


  The Mail Security Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  Mail Security Tools'' developer surface includes documentation, getting-started guide, and 11 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Mail Security Tools API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: mailsecuritytools-com-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailsecuritytools-com/mailsecuritytools-com-2026-12-08T225811.png
security:
- kind: domain-security
  name: Mail Security Tools Domain Security
  slug: mailsecuritytools-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mailsecuritytools-com-assess-and-fix-domain
  slug: mailsecuritytools-com-assess-and-fix-domain
  url: https://artifacts.apis.io/mailsecuritytools-com/skills/mailsecuritytools-com-assess-and-fix-domain.md
slug: mailsecuritytools-com
tags:
- Email Security
- Directory
- DMARC
- MSP
website: https://mailsecuritytools.com/
---
