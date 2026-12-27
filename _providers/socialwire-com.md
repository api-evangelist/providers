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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/socialwire-com/hosts/socialwire-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/socialwire-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/socialwire-com/security/socialwire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialwire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.socialwire.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialwire.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.socialwire.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/the-social-wire
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/thesocialwireclub/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.socialwire.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: socialwire.com is a French FMCG product-development agency (Social Wire) whose WordPress site offers only service pages, a contact form and a privacy policy; it links no docs, developer portal, SDK or API host, and its llms.txt, openapi.json and security.txt paths return 404 while api.socialwire.com does not resolve.
  evidence:
  - status: 200
    url: https://www.socialwire.com/
  - status: 404
    url: https://www.socialwire.com/openapi.json
  - status: 404
    url: https://www.socialwire.com/llms.txt
  - status: 200
    url: https://www.socialwire.com/contact/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Social Wire (thesocialwire.fr) is a French product development agency for fast-moving consumer goods brands. It monitors search and social trends to find category white space, optimises product concepts through influencer partnerships, assesses them with real-time consumer feedback, and handles packaging and market compliance; it also runs a club for influencers and consumers who take part in its projects. The 500 Global portfolio lists socialwire.com under the name Manifest, and the domain previously belonged to SocialWire, a 2012 seed-funded Facebook-ads startup; the site today names only Social Wire and does not mention Manifest. It publishes no public API, SDK or developer program.
image: https://www.socialwire.com/wp-content/uploads/2024/09/cropped-favicon-tsw-192x192.png
layout: provider
modified: '2026-12-23'
name: Social Wire
nav: Providers
network: true
overview: Social Wire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Development, Consumer Packaged Goods, Influencer Marketing, and Consumer Insights.
random_paper: 38
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Social Wire Domain Security
  slug: socialwire-com-domain-security
  summary_line: TLSv1.3
slug: socialwire-com
tags:
- Company
- Product Development
- Consumer Packaged Goods
- Influencer Marketing
- Consumer Insights
- Agency
- France
website: https://www.socialwire.com/
---
