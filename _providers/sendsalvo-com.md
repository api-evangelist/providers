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
api_count: 1
apis:
- description: API documentation is referenced at the Salvo guides page. No machine-readable contract was found.
  name: Salvo API
  slug: salvo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sendsalvo-com/llms/sendsalvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendsalvo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sendsalvo-com/hosts/sendsalvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendsalvo-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://sendsalvo.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://sendsalvo.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://sendsalvo.com/blog/
- group: auth
  href: https://artifacts.apis.io/sendsalvo-com/security/sendsalvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendsalvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendsalvo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendsalvo.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendsalvo.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://sendsalvo.com/pricing
coverage:
  checked: '2026-11-24'
  detail: All attempted OpenAPI spec URLs on api.sendsalvo.com returned 302 redirects to HTML pages, no JSON/YAML spec was available.
  evidence:
  - status: 302
    url: https://api.sendsalvo.com/openapi.json
  - status: 302
    url: https://api.sendsalvo.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Salvo is an AI-powered job application agent that automates the entire job search process. It creates tailored resumes and cover letters for each posting, applies on behalf of users, and offers mock interview practice. Users can start for free, with optional paid Turbo plans that increase application volume and add premium features. The platform emphasizes data privacy, storing resumes securely and not using them to train AI models. Contact is hello@sendsalvo.com.
image: https://sendsalvo.com/assets/og/salvo-og-v4.png
layout: provider
modified: '2026-11-24'
name: Salvo
nav: Providers
network: true
overview: 'Salvo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Automation, Recruiting, and Software-as-a-Service.


  Salvo''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salvo Domain Security
  slug: sendsalvo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sendsalvo-com
tags:
- Artificial Intelligence
- Job Search
- Automation
- Recruiting
- Software-as-a-Service
website: https://sendsalvo.com/
---
