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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://tilda.bio
- group: company
  title: ''
  type: Blog
  url: https://tilda.bio/articles
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tilda.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tilda.bio/terms
- group: start
  title: ''
  type: Login
  url: https://sense.tilda.bio/
- group: operate
  title: ''
  type: Support
  url: mailto:info@tilda.bio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tildaresearch
- group: auth
  href: https://artifacts.apis.io/tilda/security/tilda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tilda-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tilda.bio/
- group: auth
  href: https://artifacts.apis.io/tilda/security/tilda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilda-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tilda/well-known/tilda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tilda-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tilda/llms/tilda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tilda-llms.txt
- group: other
  href: https://artifacts.apis.io/tilda/privacy/tilda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tilda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tilda/compliance/tilda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tilda-compliance.yml
created: '2026-07-17'
description: Tilda Research deploys AI Teammates that perform the operational work of clinical trials for sponsors, CROs, and research sites — automating study workflows, data capture, trial monitoring, and regulatory compliance. Founded by Ram Yalamanchili and backed by 8VC, the company operates the Tilda Sense clinical-research platform (sense.tilda.bio) and advertises SOC 2 and HIPAA compliance via a Vanta-hosted trust center, but publishes no public developer program or API documentation.
image: https://framerusercontent.com/images/CGtJprL60ZOP5wXBxaRpfP4a7nw.png
layout: provider
modified: '2026-07-21'
name: Tilda Research
nav: Providers
network: true
overview: 'Tilda Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Research, Artificial Intelligence, and AI Agents.


  Tilda Research''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tilda/tilda-2026-09-02T163744.png
security:
- kind: domain-security
  name: Tilda Research Domain Security
  slug: tilda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tilda Research Trust Center
  slug: tilda-trust-center
  summary_line: SOC 2, HIPAA
slug: tilda
tags:
- Company
- Clinical Trials
- Clinical Research
- Artificial Intelligence
- AI Agents
- Healthcare
- Life Sciences
- Drug Development
website: https://tilda.bio
---
