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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bloomfilter/security/bloomfilter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomfilter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloomfilter.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.bloomfilter.ai/blog
- group: start
  title: ''
  type: Login
  url: https://run.bloomfilter.app/
- group: start
  title: ''
  type: SignUp
  url: https://www.bloomfilter.ai/agent-miner/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomfilter.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomfilter.ai/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bloomfilter/security/bloomfilter-trust-center.yml
  title: ''
  type: Compliance
  url: security/bloomfilter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bloomfilter/security/bloomfilter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bloomfilter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bloomfilter/well-known/bloomfilter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomfilter-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomfilter/well-known/bloomfilter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomfilter-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bloomfilter/security/bloomfilter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomfilter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomfilter/well-known/bloomfilter-security.txt
  title: ''
  type: Security
  url: well-known/bloomfilter-security.txt
- group: commercial
  href: https://artifacts.apis.io/bloomfilter/terms/bloomfilter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomfilter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomfilter/privacy/bloomfilter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomfilter-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bloomfilter/data-license/bloomfilter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomfilter-data-license.yml
created: '2026-07-17'
description: Bloomfilter is a process intelligence platform that gives enterprises end-to-end visibility, traceability, and control over how AI agents and humans execute software delivery work. It unifies data across development and design tools such as Jira, GitHub, Azure DevOps, and Figma into a structured, AI-enabled data stream and builds a connected process graph across the software development lifecycle. Teams use Bloomfilter to govern hybrid human-agent workflows through process mining, compliance monitoring, cycle-time analysis, and performance measurement, so leaders can see how work actually flows and where value is created or lost. The company is a Techstars portfolio company and was added to the API Evangelist network as a portfolio lead for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomfilter.png
layout: provider
modified: '2026-07-18'
name: Bloomfilter
nav: Providers
network: true
overview: 'Bloomfilter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Intelligence, Software Development Lifecycle, AI Agents, and Agent Governance.


  Bloomfilter''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomfilter/bloomfilter-2026-07-25T203410.png
security:
- kind: domain-security
  name: Bloomfilter Domain Security
  slug: bloomfilter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomfilter Vulnerability Disclosure
  slug: bloomfilter-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bloomfilter Trust Center
  slug: bloomfilter-trust-center
  summary_line: SOC 2 Type 2
slug: bloomfilter
tags:
- Company
- Process Intelligence
- Software Development Lifecycle
- AI Agents
- Agent Governance
- Process Mining
- Observability
- Compliance
- Workflow Automation
- DevOps
website: https://www.bloomfilter.ai/
---
