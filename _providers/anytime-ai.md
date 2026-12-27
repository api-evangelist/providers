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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.anytimeai.ai/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.anytimeai.ai/resources/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.anytimeai.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.anytimeai.ai/resources/blog/
- group: auth
  href: https://artifacts.apis.io/anytime-ai/security/anytime-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anytime-ai-trust-center.yml
- group: other
  href: https://artifacts.apis.io/anytime-ai/hosts/anytime-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anytime-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/anytime-ai/security/anytime-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anytime-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anytimeai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anytimeai.ai/security/
- group: start
  title: ''
  type: Login
  url: https://enterprise.anytimeai.ai/auth/amplify/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.anytimeai.ai/book-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anytimeai-wordpress-storage.s3.us-east-1.amazonaws.com/2025/08/29161539/Anytime-AI-Data-Privacy-and-Security.pdf
- group: other
  href: https://artifacts.apis.io/anytime-ai/privacy/anytime-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anytime-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anytime-ai/compliance/anytime-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anytime-ai-compliance.yml
coverage:
  checked: 2026-09-25
  detail: Developer portal pages render via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://dev.anytimeai.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Anytime AI provides an AI‑powered legal assistant platform for plaintiff lawyers, offering tools for case analysis, discovery, demand letters, and settlement strategy. The company focuses on complex litigation, delivering a personalized agentic co‑worker that helps settle cases faster and at higher values. Its SaaS solution includes practice‑area specific modules such as personal injury, nursing‑home litigation, medical malpractice, truck accidents, and traumatic brain injury, with a roadmap for version 3.0.
image: https://framerusercontent.com/assets/8LZa600hJwt5uutnkTkBsVkPu1s.png
layout: provider
modified: '2026-09-25'
name: Anytime AI
nav: Providers
network: true
overview: 'Anytime AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Litigation, Software-as-a-Service, and Plaintiff Lawyers.


  Anytime AI''s developer surface includes engineering blog, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anytime-ai/anytime-ai-2026-10-11T095824.png
security:
- kind: domain-security
  name: Anytime AI Domain Security
  slug: anytime-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Anytime AI Trust Center
  slug: anytime-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: anytime-ai
tags:
- Artificial Intelligence
- Legal Tech
- Litigation
- Software-as-a-Service
- Plaintiff Lawyers
website: https://www.anytimeai.ai/
---
