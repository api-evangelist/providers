---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agentic_access: false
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
    pagination_ratio: false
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.thefoodassembly.com
  baseurl_source: declared
  description: Assembly ("hive") membership for the authenticated member.
  name: La Ruche qui dit Oui! Assemblies API
  slug: la-ruche-qui-dit-oui-assemblies-api
- baseURL: https://api.thefoodassembly.com
  baseurl_source: declared
  description: OAuth 2 token issuance.
  name: La Ruche qui dit Oui! Authentication API
  slug: la-ruche-qui-dit-oui-authentication-api
- baseURL: https://api.thefoodassembly.com
  baseurl_source: declared
  description: Basket, orders and payment.
  name: La Ruche qui dit Oui! Orders API
  slug: la-ruche-qui-dit-oui-orders-api
- baseURL: https://api.thefoodassembly.com
  baseurl_source: declared
  description: Products and offers on sale for a distribution.
  name: La Ruche qui dit Oui! Sale API
  slug: la-ruche-qui-dit-oui-sale-api
artifact_total: 14
collections:
- collection_type: open
  name: The Food Assembly Assemblies API
  slug: open-la-ruche-qui-dit-oui-assemblies-api
- collection_type: open
  name: The Food Assembly Assemblies Authentication API
  slug: open-la-ruche-qui-dit-oui-authentication-api
- collection_type: open
  name: The Food Assembly Assemblies Orders API
  slug: open-la-ruche-qui-dit-oui-orders-api
- collection_type: open
  name: The Food Assembly Assemblies Sale API
  slug: open-la-ruche-qui-dit-oui-sale-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://laruchequiditoui.fr/fr/what-the-field/feed/
- group: agent
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/mcp/la-ruche-qui-dit-oui-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/la-ruche-qui-dit-oui-mcp.yml
- group: auth
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/security/la-ruche-qui-dit-oui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-ruche-qui-dit-oui-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/authentication/la-ruche-qui-dit-oui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/la-ruche-qui-dit-oui-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://laruchequiditoui.fr
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lrqdo
- group: operate
  title: ''
  type: Support
  url: https://support.crowdfarming.com/l/fr
- group: operate
  title: ''
  type: HelpCenter
  url: https://laruchequiditoui.fr/en/open-incident
- group: start
  title: ''
  type: SignUp
  url: https://laruchequiditoui.fr/fr/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laruchequiditoui.fr/fr/tos
- group: company
  title: ''
  type: Blog
  url: https://laruchequiditoui.fr/fr/what-the-field/
- group: agent
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/llms/la-ruche-qui-dit-oui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-ruche-qui-dit-oui-llms.txt
- group: design
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/conventions/la-ruche-qui-dit-oui-conventions.yml
  title: ''
  type: Conventions
  url: conventions/la-ruche-qui-dit-oui-conventions.yml
- group: design
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/errors/la-ruche-qui-dit-oui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/la-ruche-qui-dit-oui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/lifecycle/la-ruche-qui-dit-oui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/la-ruche-qui-dit-oui-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/conformance/la-ruche-qui-dit-oui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-ruche-qui-dit-oui-conformance.yml
- group: design
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/data-model/la-ruche-qui-dit-oui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/la-ruche-qui-dit-oui-data-model.yml
- group: other
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/overlays/la-ruche-qui-dit-oui-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/la-ruche-qui-dit-oui-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/la-ruche-qui-dit-oui/eligibility/la-ruche-qui-dit-oui-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/la-ruche-qui-dit-oui-eligibility.yml
created: '2026-07-17'
description: La Ruche qui dit Oui! is a French direct-from-farmer food marketplace, founded in Paris in 2010 and known in English-speaking markets as The Food Assembly. It connects members with local and European producers through neighbourhood assemblies ("ruches" / hives) and, since a May 2025 merger with CrowdFarming, through direct home delivery of seasonal boxes, subscriptions and harvest "adoptions" in which a member reserves the output of a specific tree, hive or plot for a season. The company operated a public member-facing REST API documented as the Food Assembly API — OAuth 2 token issuance, assembly membership, distribution product and offer listings, and the basket/order payment flow — published as an API Blueprint in the lrqdo/developer repository. That developer documentation has not been updated since 2017, and there is no current developer portal, but the API host remains live behind bearer authentication.
image: https://laruchequiditoui.fr/img/seo/og-image.jpg
layout: provider
modified: '2026-10-06'
name: La Ruche qui dit Oui!
nav: Providers
network: true
overview: 'La Ruche qui dit Oui! is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Assemblies API, Authentication API, Orders API, and 1 more. Tagged areas include Company, Food, Agriculture, Marketplace, and E-Commerce.


  The La Ruche qui dit Oui! catalog on APIs.io includes 1 Spectral governance ruleset.


  La Ruche qui dit Oui!''s developer surface includes authentication, support, signup flow, engineering blog, and 16 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: La Ruche qui dit Oui! API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: la-ruche-qui-dit-oui-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 15.6
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 25.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/la-ruche-qui-dit-oui/la-ruche-qui-dit-oui-2026-10-11T191056.png
security:
- kind: authentication
  name: La Ruche qui dit Oui! Authentication
  slug: la-ruche-qui-dit-oui-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: La Ruche qui dit Oui! Domain Security
  slug: la-ruche-qui-dit-oui-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: la-ruche-qui-dit-oui-authenticate-and-read-membership
  slug: la-ruche-qui-dit-oui-authenticate-and-read-membership
  url: https://artifacts.apis.io/la-ruche-qui-dit-oui/skills/la-ruche-qui-dit-oui-authenticate-and-read-membership.md
- name: la-ruche-qui-dit-oui-browse-distribution-catalogue
  slug: la-ruche-qui-dit-oui-browse-distribution-catalogue
  url: https://artifacts.apis.io/la-ruche-qui-dit-oui/skills/la-ruche-qui-dit-oui-browse-distribution-catalogue.md
- name: la-ruche-qui-dit-oui-checkout-and-pay-basket
  slug: la-ruche-qui-dit-oui-checkout-and-pay-basket
  url: https://artifacts.apis.io/la-ruche-qui-dit-oui/skills/la-ruche-qui-dit-oui-checkout-and-pay-basket.md
slug: la-ruche-qui-dit-oui
tags:
- Company
- Food
- Agriculture
- Marketplace
- E-Commerce
- Local Food
- Sustainability
- France
website: https://laruchequiditoui.fr
---
